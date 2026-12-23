"""بهبود ۱ و ۳: انتخاب هدف با نام + داشبورد راهنما."""
import pytest

from karagah import db, ui
from karagah.bot import GAMES, handle
from karagah.engine import Game, RuleError
from karagah.models import Custody, Phase


@pytest.fixture(autouse=True)
def fresh():
    db.reset(":memory:")
    GAMES.clear()
    yield
    GAMES.clear()


def _started(chat=860, n=10, case=5):
    handle("new", chat, 1, "Host")
    for i in range(2, n + 1):
        handle("join", chat, i, f"P{i}")
    handle("startgame", chat, 1, arg=str(case))
    return GAMES[chat]


def _role(g, name):
    return next(p for p in g.s.players.values() if p.role == name)


def _cbs(kbd):
    return [b["callback_data"] for row in kbd["inline_keyboard"] for b in row]


def _labels(kbd):
    return [b["text"] for row in kbd["inline_keyboard"] for b in row]


# ---------- بهبود ۱: دکمه‌ی هدف با نام ----------
def test_panel_lists_targets_by_name_not_id():
    g = _started()
    killer = _role(g, "قاتل")
    r = handle("act", 860, killer.uid)
    assert r["ok"] and r["private"]
    labels = _labels(r["keyboard"])
    # نام بازیکن‌ها روی دکمه‌هاست
    others = [p.name for p in g.s.alive_players() if p.uid != killer.uid]
    assert any(n in "".join(labels) for n in others)
    assert "قتل" in r["text"]


def test_panel_buttons_carry_the_action_callback():
    g = _started()
    killer = _role(g, "قاتل")
    cbs = _cbs(handle("act", 860, killer.uid)["keyboard"])
    victim = next(p.uid for p in g.s.alive_players() if p.uid != killer.uid)
    assert f"act:{victim}" in cbs


def test_tapping_a_target_records_the_action():
    g = _started()
    killer = _role(g, "قاتل")
    victim = next(p.uid for p in g.s.alive_players() if p.uid != killer.uid)
    r = handle("act", 860, killer.uid, arg=str(victim))
    assert r["ok"] and r["private"]
    assert g.s.night_actions.get(f"kill:{killer.uid}") == victim
    assert g.s.players[victim].name in r["text"]


def test_panel_marks_the_current_choice():
    g = _started()
    killer = _role(g, "قاتل")
    victim = next(p.uid for p in g.s.alive_players() if p.uid != killer.uid)
    handle("act", 860, killer.uid, arg=str(victim))
    r = handle("act", 860, killer.uid)
    assert "✅" in "".join(_labels(r["keyboard"]))
    assert g.s.players[victim].name in r["text"]


def test_illegal_targets_are_not_offered():
    """دکمه‌ها از همان قواعدِ موتور می‌آیند — خودِ قاتل در فهرست نیست."""
    g = _started()
    killer = _role(g, "قاتل")
    assert killer.uid not in g.legal_targets(killer.uid)
    assert f"act:{killer.uid}" not in _cbs(handle("act", 860, killer.uid)["keyboard"])


def test_doctor_cannot_be_offered_last_nights_target():
    g = _started()
    doc = _role(g, "پزشک")
    a = next(p.uid for p in g.s.alive_players() if p.uid != doc.uid)
    g.night_action(doc.uid, a)
    g.resolve_night()
    g.s.phase = Phase.NIGHT
    assert a not in g.legal_targets(doc.uid)       # دو شب پیاپی ممنوع


def test_roleless_player_gets_a_clear_message():
    g = _started()
    plain = next((p for p in g.s.alive_players()
                  if not __import__("karagah.roles", fromlist=["ROLES"]).ROLES[p.role].ability), None)
    if plain is None:
        pytest.skip("این ترکیب نقش بی‌اکشن ندارد")
    r = handle("act", 860, plain.uid)
    assert r["ok"] and "اکشن شبانه ندارد" in r["text"]


def test_hunter_panel_sets_last_shot():
    g = _started()
    hunter = _role(g, "شکارچی")
    victim = next(p.uid for p in g.s.alive_players() if p.uid != hunter.uid)
    cbs = _cbs(handle("act", 860, hunter.uid)["keyboard"])
    assert f"hunter:{victim}" in cbs
    handle("hunter", 860, hunter.uid, arg=str(victim))
    assert hunter.hunter_target == victim


def test_night_command_without_arg_opens_the_panel():
    g = _started()
    killer = _role(g, "قاتل")
    r = handle("night", 860, killer.uid)
    assert r["ok"] and r["keyboard"]              # دیگر خطای «آیدی بده» نیست


# ---------- بهبود ۳: داشبورد ----------
def test_dashboard_shows_phase_and_next_step():
    g = _started()
    r = handle("dashboard", 860, 1)
    assert g.s.phase.value in r["text"]
    assert "قدم بعدی" in r["text"]
    assert "اکشن" in r["text"]


def test_night_dashboard_is_identical_before_and_after_a_secret_action():
    """اگر داشبورد با اکشن دادنِ قاتل عوض شود، زمانِ اکشنش لو می‌رود."""
    g = _started()
    killer = _role(g, "قاتل")
    before = handle("dashboard", 860, 1)["text"]
    victim = next(p.uid for p in g.s.alive_players() if p.uid != killer.uid)
    handle("act", 860, killer.uid, arg=str(victim))
    after = handle("dashboard", 860, 1)["text"]
    assert killer.uid not in g.pending_actors()    # موتور می‌داند
    assert before == after                         # ولی گروه چیزی نمی‌بیند
    assert "محرمانه" in after


def test_dashboard_pending_tracks_votes():
    g = _started()
    handle("dawn", 860); handle("discuss", 860); handle("vote", 860)
    voters = [p.uid for p in g.s.alive_players() if p.can_vote]
    assert set(g.pending_actors()) == set(voters)
    target = next(u for u in voters if u != voters[0])
    handle("castvote", 860, voters[0], arg=str(target))
    assert voters[0] not in g.pending_actors()


def test_dashboard_button_matches_phase():
    g = _started()
    # نسخه ۱۱: شب را تصمیمِ همه یا مهلت می‌بندد؛ دکمه‌ی «پایان شب» برای بازیکن همیشه خطا می‌داد
    assert "act" in _cbs(ui.dashboard_kb(g.s)) and "dawn" not in _cbs(ui.dashboard_kb(g.s))
    handle("dawn", 860)
    assert "discuss" in _cbs(ui.dashboard_kb(g.s))
    handle("discuss", 860)
    assert {"vote", "readyvote"} <= set(_cbs(ui.dashboard_kb(g.s)))
    handle("vote", 860)
    assert "closevote" in _cbs(ui.dashboard_kb(g.s))


# ---------- داشبورد نباید نقش‌های اکشن‌دار را لو بدهد ----------
def test_night_dashboard_does_not_name_power_role_holders():
    g = _started()
    pending = g.pending_actors()
    assert pending
    text = handle("dashboard", 860, 1)["text"]
    named = [u for u in pending if f"{g.s.players[u].name} ⏳" in text]
    assert not named                              # هیچ‌کس با ⏳ علامت نمی‌خورد
    assert "محرمانه" in text
    assert str(len(pending)) in text              # فقط تعداد


def test_night_remind_leaks_neither_names_nor_counts():
    g = _started()
    r = handle("remind", 860, 1)
    assert r["ok"]
    pending = g.pending_actors()
    assert pending                                 # واقعاً کسی مانده
    for u in pending:                              # نه نام
        assert g.s.players[u].name not in r["text"]
    assert str(len(pending)) not in r["text"]      # نه تعداد
    vanilla = [p for p in g.s.players.values() if p.uid not in pending]
    assert vanilla                                 # ترکیب نقش بی‌اکشن هم دارد


def test_night_remind_is_stable_across_polling():
    """پیامِ یادآوری نباید با اکشن دادنِ یک نفر تغییر کند."""
    g = _started()
    before = handle("remind", 860, 1)["text"]
    actor = g.pending_actors()[0]
    handle("act", 860, actor, arg=str(g.legal_targets(actor)[0]))
    assert handle("remind", 860, 1)["text"] == before


def test_vote_phase_may_name_pending_voters():
    """در رای‌گیری، «چه کسی رای نداده» اطلاعات محرمانه نیست."""
    g = _started()
    handle("dawn", 860); handle("discuss", 860); handle("vote", 860)
    text = handle("dashboard", 860, 1)["text"]
    assert "منتظر:" in text
    assert any(g.s.players[u].name in text for u in g.pending_actors())
