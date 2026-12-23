"""نسخه ۱۱: دکمه‌های تمیزتر و گیم‌پلیِ تازه (از بررسیِ ربات‌های مافیا/گرگینه‌ی پرطرفدار).

- «✋ آماده‌ی رای‌ام»: اکثریت که آماده شد، رای‌گیری همین حالا شروع می‌شود
- «🧾 رای‌ها»: بعد از بستنِ رای، شمارِ هر نامزد (و در رایِ علنی، چه کسی به چه کسی)
- «🤫 پیام به هم‌تیمی»: تیمِ قاتل از راهِ ربات با هم حرف می‌زند
- ابزارِ بازجو در پیویِ خودش، نه روی کارتِ گروه؛ دکمه‌ی بی‌اثرِ «پایان شب» حذف شد
- راوی: هر شب/روز یک جمله‌ی تازه
"""
import pytest

from karagah import bot, db, ui
from karagah.bot import GAMES, handle
from karagah.models import Align, Phase

CHAT = -11011


@pytest.fixture(autouse=True)
def fresh():
    db.reset(":memory:")
    GAMES.clear()
    bot._PENDING.clear()
    bot.CARDS.clear()
    yield
    GAMES.clear()


def _cbs(kb):
    return [b.get("callback_data") for row in (kb or {}).get("inline_keyboard", []) for b in row]


def _started(n=8, case="5"):
    handle("new", CHAT, 1, "Host")
    for i in range(2, n + 1):
        handle("join", CHAT, i, f"P{i}")
    handle("startgame", CHAT, 1, arg=case)
    return GAMES[CHAT]


def _to_discussion(g):
    handle("dawn", CHAT)
    if g.awaiting_verdict():
        handle("verdict", CHAT, g.s.officer_uid, arg=f"{g.s.suspect_uid}:0")
    handle("discuss", CHAT, 1)
    assert g.s.phase is Phase.DISCUSSION


# ── ✋ آماده‌ی رای ────────────────────────────────────────────────────────
def test_majority_ready_opens_the_vote_early_and_each_tap_is_a_popup():
    g = _started()
    _to_discussion(g)
    voters = [p.uid for p in g.s.alive_players() if p.can_vote]
    need = g.ready_vote_need()
    assert need == len(voters) // 2 + 1
    for i, u in enumerate(voters[:need - 1]):
        r = handle("readyvote", CHAT, u)
        assert r["ok"] and r["toast"].startswith("✋") and g.s.phase is Phase.DISCUSSION
    view = bot.clock_view(CHAT)
    assert f"{need - 1}/{need}".translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")) in view["text"]
    r = handle("readyvote", CHAT, voters[need - 1])              # نفرِ اکثریت
    assert g.s.phase is Phase.VOTE and r.get("card") and "رای‌گیری" in r["text"]
    assert not r.get("toast")                                     # کارتِ رای به گروه می‌رود، نه پیامِ شناور
    assert g.s.ready_vote == []


def test_ready_can_be_taken_back_and_only_counts_during_discussion():
    g = _started()
    with pytest.raises(Exception):
        g.ready_to_vote(1)                                        # شب
    r = handle("readyvote", CHAT, 1)
    assert not r["ok"]
    _to_discussion(g)
    u = next(p.uid for p in g.s.alive_players() if p.can_vote)
    handle("readyvote", CHAT, u)
    r = handle("readyvote", CHAT, u)
    assert r["toast"].startswith("↩️") and u not in g.s.ready_vote


def test_discussion_card_offers_ready_and_vote_buttons():
    g = _started()
    handle("dawn", CHAT)
    if g.awaiting_verdict():
        handle("verdict", CHAT, g.s.officer_uid, arg=f"{g.s.suspect_uid}:0")
    r = handle("discuss", CHAT, 1)
    assert {"readyvote", "vote"} <= set(_cbs(r["keyboard"]))
    assert "✋" in r["text"]


# ── 🧾 رای‌ها ──────────────────────────────────────────────────────────────
def _vote_one(g, target_uid, anon=True):
    g.s.vote_anon = anon
    handle("vote", CHAT, 1)
    voters = [p.uid for p in g.s.alive_players() if p.can_vote]
    for v in voters:
        handle("castvote", CHAT, v, arg=str(target_uid if v != target_uid else 0))
    return handle("closevote", CHAT, 1)


def test_vote_breakdown_is_announced_and_names_voters_only_when_open():
    g = _started()
    _to_discussion(g)
    target = next(p for p in g.s.alive_players() if p.can_speak and p.uid != 1)
    r = _vote_one(g, target.uid, anon=True)
    assert "🧾" in r["text"] and target.name in r["text"] and "⬅️" not in r["text"]

    GAMES.clear(); bot.CARDS.clear()
    g = _started()
    _to_discussion(g)
    target = next(p for p in g.s.alive_players() if p.can_speak and p.uid != 1)
    r = _vote_one(g, target.uid, anon=False)
    assert "⬅️" in r["text"]                                       # رایِ علنی: چه کسی به چه کسی


def test_vote_keyboard_puts_two_candidates_per_row():
    g = _started()
    _to_discussion(g)
    r = handle("vote", CHAT, 1)
    rows = r["keyboard"]["inline_keyboard"]
    cand_rows = [row for row in rows if all((b.get("callback_data") or "").startswith("vote:")
                                            and b["callback_data"] != "vote:0" for b in row)]
    assert cand_rows and max(len(row) for row in cand_rows) == 2


# ── 🔦 بازجو: ابزار در پیوی، نه روی کارتِ گروه ──────────────────────────
def test_interrogation_card_is_public_and_the_interrogator_gets_tools_privately():
    g = _started()
    _to_discussion(g)
    target = next(p for p in g.s.alive_players() if p.can_speak and p.uid not in (1, g.s.officer_uid))
    r = _vote_one(g, target.uid)
    assert g.s.suspect_uid == target.uid and g.s.phase is Phase.INTERROGATION
    group_cbs = set(_cbs(r["keyboard"]))
    assert not group_cbs & {"ask", "hints", "pass", "dawn"}
    assert not any(c and c.startswith("ver:") for c in group_cbs)
    dm = [m for m in r.get("outbox", []) if m["chat"] == g.s.officer_uid]
    assert dm and {"ask", "hints", "pass"} <= set(_cbs(dm[-1]["keyboard"]))
    assert not any(c and c.startswith("verdict:") for c in _cbs(dm[-1]["keyboard"]))  # حکم صبح است
    panel = handle("act", CHAT, g.s.officer_uid)                              # پنلِ پیویِ بازجو
    assert {"ask", "hints", "pass"} <= set(_cbs(panel["keyboard"]))


def test_no_dead_end_night_button_on_group_cards():
    g = _started()
    view = bot.clock_view(CHAT)
    assert "dawn" not in _cbs(view["keyboard"]) and "act" in _cbs(view["keyboard"])


# ── 🤫 پیام به هم‌تیمی ──────────────────────────────────────────────────
def test_killer_team_chat_reaches_only_living_teammates():
    g = _started(n=9)
    team = [p for p in g.s.alive_players() if p.align is Align.KILLER]
    assert len(team) >= 2
    a, b = team[0], team[1]
    panel = handle("act", CHAT, a.uid)
    assert "team" in _cbs(panel["keyboard"])
    r = handle("team", CHAT, a.uid)
    assert r["ok"] and bot._PENDING.get(a.uid)                    # منتظرِ متن
    bot._PENDING.clear()
    r = handle("team", CHAT, a.uid, arg="امشب سراغ *کارآگاه* برویم")
    assert r["ok"] and r["private"]
    to = {m["chat"] for m in r["outbox"]}
    assert to == {q.uid for q in team if q.uid != a.uid}
    assert all("*کارآگاه*" not in m["text"] and "کارآگاه" in m["text"] for m in r["outbox"])  # بی‌Markdownِ تزریقی


def test_team_chat_is_refused_to_citizens():
    g = _started()
    citizen = next(p for p in g.s.alive_players() if p.align is Align.CITY)
    r = handle("team", CHAT, citizen.uid, arg="سلام")
    assert not r["ok"] and not r.get("outbox")
    assert "team" not in _cbs(handle("act", CHAT, citizen.uid)["keyboard"])


# ── راوی ────────────────────────────────────────────────────────────────
def test_narrator_varies_by_day_but_is_stable_within_a_phase():
    lines = {ui.narrate("night", CHAT, d) for d in range(1, 9)}
    assert len(lines) >= 3
    assert ui.narrate("night", CHAT, 2) == ui.narrate("night", CHAT, 2)


def test_case_file_groups_clues_by_place():
    g = _started()
    text = ui.board(g.s)
    for place in {c["place"] for c in g.s.clues}:
        assert text.count(f"📍 {place}\n") <= 1


def test_fate_pair_death_is_announced_even_from_jail():
    """یافته‌ی ۳۰۰۰ بازیِ خودکار: عضوِ زوج سرنوشت در حبس می‌مرد و گزارش صبح دلیلش را نمی‌گفت."""
    from karagah.models import Custody
    g = _started(n=8)
    a, b = list(g.s.players)[2], list(g.s.players)[3]
    g.s.fate_pair = (a, b)
    g.s.players[b].custody = Custody.TEMP_JAIL
    killed = g._eliminate([a])
    assert set(killed) == {a, b}
    line = g.s.log[-1]
    assert line.startswith("💔") and g.s.players[b].name in line and "بازداشت" in line


def test_rematch_mid_game_asks_before_wiping_the_running_game():
    """یافته‌ی بازیکن‌های شلوغ‌کار: «🔁 دور دوباره» وسطِ بازی با یک تپ بازی را پاک می‌کرد."""
    g = _started()
    bot.LAST_ROSTER[CHAT] = [(p.uid, p.name) for p in g.s.players.values()]
    r = handle("rematch", CHAT, 1)
    assert GAMES[CHAT] is g and "در جریان است" in r["text"]
    assert "rematch:confirm" in _cbs(r["keyboard"])
    assert not handle("rematch", CHAT, 2, arg="confirm")["ok"]          # فقط میزبان
    assert GAMES[CHAT] is g
    handle("rematch", CHAT, 1, arg="confirm")
    assert GAMES[CHAT] is not g and GAMES[CHAT].s.phase is Phase.LOBBY


def test_hunter_shot_lands_on_a_target_sentenced_to_life_the_same_dawn():
    """یافته‌ی ۱۵۷۵ بازیِ خودکار: شکارچی و هدفش هم‌زمان حبس ابد می‌گرفتند و شلیک بی‌صدا هدر می‌رفت."""
    from karagah.models import Custody
    g = _started(n=8)
    h_uid, t_uid = list(g.s.players)[2], list(g.s.players)[3]
    hunter, tgt = g.s.players[h_uid], g.s.players[t_uid]
    hunter.role, hunter.hunter_target = "شکارچی", t_uid
    for p in (hunter, tgt):
        p.custody, p.custody_nights = Custody.TEMP_JAIL, g.temp_jail_nights - 1
    g.s.fate_pair = None
    r = g.resolve_night()
    assert hunter.custody is Custody.LIFE_JAIL and hunter.alive
    assert not tgt.alive and t_uid in r["killed"]
    assert any(l.startswith("🏹") and tgt.name in l for l in g.s.log)
