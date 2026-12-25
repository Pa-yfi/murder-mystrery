"""هر بازی قرعه‌ی خودش را دارد — حتی در همان گروه، با همان آدم‌ها و همان ترتیبِ ورود.

قبلاً دانه‌ی بازی شناسه‌ی گروه بود: نفرِ دومِ لابی در هر بازیِ آن گروه همان نقش را می‌گرفت و
رویداد شب، سرنخ‌ها و مشخصات هم تکرار می‌شدند.
"""
import json

import pytest

from karagah import bot
from karagah.bot import GAMES, handle
from karagah.engine import Game
from karagah.models import Phase

CHAT = -100777
NAMES = ["Arash", "Sara", "Mehdi", "Nima", "Leila", "Ali"]


@pytest.fixture(autouse=True)
def real_seeds(monkeypatch):
    monkeypatch.setattr(bot, "FIXED_SEEDS", False)
    yield
    GAMES.clear()


def _deal(how="new"):
    if how == "new":
        GAMES.pop(CHAT, None)
        handle("new", CHAT, 1, NAMES[0])
        for u, n in enumerate(NAMES[1:], 2):
            handle("join", CHAT, u, n)
    else:
        GAMES[CHAT].s.phase = Phase.END
        bot.LAST_ROSTER[CHAT] = list(enumerate(NAMES, 1))      # پایانِ بازی این را ثبت می‌کند
        assert handle(how, CHAT, 1, NAMES[0])["ok"]
    handle("startgame", CHAT, 1, NAMES[0], arg="force")
    g = GAMES[CHAT]
    assert g.s.phase is Phase.NIGHT
    return g


def _killer(g):
    return next(p.uid for p in g.s.players.values() if p.role == "قاتل")


@pytest.mark.parametrize("how", ["new", "rematch"])
def test_same_group_gets_a_new_deal_every_game(how):
    _deal()
    games = [_deal(how) for _ in range(40)]
    # احتمالِ اینکه ۴۰ قرعه‌ی منصفانه کمتر از ۳ قاتلِ متفاوت بدهد عملاً صفر است
    assert len({_killer(g) for g in games}) >= 3
    traits = {json.dumps(g.s.players[2].traits, sort_keys=True) for g in games}
    assert len(traits) >= 10
    assert len({g.salt for g in games}) == 40


def test_night_randomness_follows_the_game_not_the_group():
    a, b, old = Game(CHAT, salt=1), Game(CHAT, salt=2), Game(CHAT)
    assert (a.salt, b.salt) == (1, 2)
    assert old.salt == CHAT                  # اسنپ‌شاتِ نسخه‌های قبل همان مسیرِ خودش را ادامه می‌دهد
    del old.s.__dict__["salt"]
    assert old.salt == CHAT


def test_the_live_bot_never_uses_fixed_seeds():
    import importlib.util
    spec = importlib.util.find_spec("karagah.bot")
    src = open(spec.origin, encoding="utf-8").read()
    assert "\nFIXED_SEEDS = False" in src
    assert "Game(chat, seed=chat" not in src
