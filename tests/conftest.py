"""تست‌ها با قرعه‌ی ثابت (هر گروه همیشه همان نقش‌ها)؛ رباتِ واقعی برای هر بازی دانه‌ی تصادفی می‌گیرد."""
import pytest

from karagah import bot


@pytest.fixture(autouse=True)
def fixed_seeds(monkeypatch):
    monkeypatch.setattr(bot, "FIXED_SEEDS", True)
