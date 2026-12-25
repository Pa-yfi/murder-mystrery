"""میزِ زنده برای بازیکن‌های هوش مصنوعی (agentهای واقعی، نه اسکریپت).

    python -m playtest.live --players "1:Host,2:سارا,3:Reza,4:مریم,5:Nima,6:کاوه" --port 8765

همان ربات و همان تلگرامِ شبیه‌سازی‌شده‌ی playtest.table، ولی با ساعتِ واقعی و تیکِ هر ثانیه (مثل
_timer_job). هر بازیکن فقط گروه و پیویِ خودش را می‌بیند و با playtest/live_cli.py بازی می‌کند:
دیدن، زدنِ دکمه، نوشتن در گروه، جواب دادن به پرسشِ ربات، و گزارشِ باگ.

مهلت‌ها کوتاه‌اند (پیش‌فرض: شب ۷۵ ثانیه، گفتگو ۱۰۰) تا یک بازی ۱۰ تا ۱۵ دقیقه طول بکشد.
رونوشتِ کامل (هر پیامِ ربات و هر کارِ هر بازیکن) و خطاهای داخلی در --out ذخیره می‌شود.
"""
from __future__ import annotations

import argparse
import json
import logging
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from karagah import bot, config, db, engine
from karagah.models import Phase

from .report import Report
from .table import Message, Telegram

GROUP = -880088
LOCK = threading.RLock()
RLM = "\u200f"


class RealClock:
    """ساعتِ واقعی: بازیکن‌های هوش مصنوعی در زمانِ واقعی فکر می‌کنند؛ advance کاری نمی‌کند."""

    def time(self) -> float:
        return time.time()

    def advance(self, sec: float) -> None:
        pass


class Live:
    def __init__(self, players: dict, out: Path, games: int):
        self.players = players                 # uid → name
        self.out = out
        self.games_wanted = games
        self.games_done = 0
        self.report = Report()
        self.tg = Telegram(GROUP, self.report)
        bot.FIXED_SEEDS = False              # مثل رباتِ واقعی: هر بازی قرعه‌ی تازه (قبلاً هر دو بازیِ AI یک نقشه داشتند)
        self.tg.clock = RealClock()
        bot._time = self.tg.clock
        engine._time = self.tg.clock
        self.tg.names.update(players)
        self.transcript = out / "transcript.md"
        self.findings = out / "agent_findings.md"
        self.events = []
        self.last_phase = None
        self.errors = []
        out.mkdir(parents=True, exist_ok=True)
        self.transcript.write_text("# رونوشتِ میزِ زنده\n", encoding="utf-8")
        self.findings.write_text("# گزارشِ بازیکن‌های هوش مصنوعی\n", encoding="utf-8")

    # ── ثبت ──
    def log(self, line: str) -> None:
        with self.transcript.open("a", encoding="utf-8") as f:
            f.write(line.replace(RLM, "") + "\n")

    def _seen(self) -> int:
        return max((m.mid for box in self.tg.chats.values() for m in box), default=0)

    def _log_new(self, before: int) -> None:
        for chat, box in self.tg.chats.items():
            for m in box:
                if m.mid > before:
                    where = "گروه" if chat == GROUP else f"پیویِ {self.players.get(chat, chat)}"
                    btns = " | ".join(b["text"] for b in m.buttons())
                    self.log(f"\n**🤖 ربات → {where}** ({m.cause}) #{m.mid}\n```\n{m.text}\n```"
                             + (f"\nدکمه‌ها: {btns}" if btns else ""))
                    if "خطای داخلی" in m.text:
                        self.errors.append((m.cause, m.text[:200]))

    def _watch_phase(self) -> None:
        g = bot.GAMES.get(GROUP)
        ph = (g.s.phase, g.s.day) if g else None
        if ph != self.last_phase:
            self.last_phase = ph
            if g:
                self.log(f"\n---\n### ⏱️ فاز: {g.s.phase.value} — روز {g.s.day}  ({time.strftime('%H:%M:%S')})")
                if g.s.phase is Phase.END and g.s.winner:
                    self.games_done += 1
                    roles = ", ".join(f"{p.name}={p.role}" for p in g.s.players.values())
                    self.log(f"\n## 🏁 بازیِ {self.games_done} تمام شد — برنده: {g.s.winner}\nنقش‌ها: {roles}")

    def act(self, uid: int, what: str, fn):
        """هر کارِ بازیکن زیرِ قفل؛ پیام‌های تازه‌ی ربات در رونوشت ثبت می‌شود."""
        with LOCK:
            before = self._seen()
            self.log(f"\n👤 **{self.players.get(uid, uid)}**: {what}")
            try:
                res = fn()
            except AssertionError as e:          # دکمه روی آن پیام نیست/دیده نمی‌شود
                res = {"error": str(e)}
            except Exception as e:               # خطای خودِ ربات یا شبیه‌ساز
                logging.exception("live act failed")
                self.errors.append((what, repr(e)))
                res = {"error": f"{type(e).__name__}: {e}"}
            self._log_new(before)
            self._watch_phase()
            return res

    def tick(self) -> None:
        with LOCK:
            before = self._seen()
            try:
                self.tg.timer_job()
            except Exception as e:
                logging.exception("timer failed")
                self.errors.append(("timer", repr(e)))
            self._log_new(before)
            self._watch_phase()

    # ── دیدِ یک بازیکن ──
    def view(self, uid: int, n: int = 10) -> dict:
        with LOCK:
            msgs = [m for chat in (GROUP, uid) for m in self.tg.chats.get(chat, [])]
            msgs.sort(key=lambda m: m.mid)
            out = []
            for m in msgs[-n:]:
                said = m.cause.startswith("chat:")
                who = self.players.get(int(m.cause.split(":")[1]), "?") if said else None
                out.append({"mid": m.mid, "where": "group" if m.chat == GROUP else "dm",
                            "from": who or "🤖 ربات",
                            "text": m.text.replace(RLM, ""),
                            "buttons": [{"i": i, "text": b["text"]} for i, b in enumerate(m.buttons())]})
            g = bot.GAMES.get(GROUP)
            toasts = [t.text for t in self.tg.toasts if t.chat == uid][-3:]
            return {"you": self.players.get(uid), "uid": uid,
                    "phase": g.s.phase.value if g else "بدون بازی",
                    "day": g.s.day if g else 0,
                    "seconds_left": g.remaining() if g else None,
                    "games_finished": self.games_done, "games_wanted": self.games_wanted,
                    "series_over": self.games_done >= self.games_wanted,
                    "your_recent_popups": toasts, "messages": out}

    def press(self, uid: int, mid: int, i: int):
        msg = next((m for box in self.tg.chats.values() for m in box if m.mid == mid), None)
        if msg is None:
            return {"error": "این پیام دیگر نیست"}
        btns = msg.buttons()
        if not 0 <= i < len(btns):
            return {"error": "این دکمه روی آن پیام نیست (شاید پیام ویرایش شده؛ دوباره view بگیر)"}
        b = btns[i]

        def go():
            r = self.tg.press(uid, msg, b)
            if r is None:
                return {"note": "لینک بیرون از ربات (اشتراک/افزودن به گروه) یا تپِ تکراری"}
            return {"ok": r.ok, "reply_where": "group" if r.chat == GROUP else "dm/popup",
                    "reply": r.text.replace(RLM, "")[:1500]}
        return self.act(uid, f"دکمه «{b['text']}» روی #{mid}", go)

    def say(self, uid: int, text: str):
        return self.act(uid, f"در گروه می‌نویسد: «{text}»",
                        lambda: (self.tg.chat(uid, text), {"ok": True})[1])

    def type_dm(self, uid: int, text: str):
        def go():
            r = self.tg.type_text(uid, text)
            return {"ok": r.ok, "reply": r.text.replace(RLM, "")[:1500]}
        return self.act(uid, f"در پیوی می‌نویسد: «{text}»", go)

    def cmd(self, uid: int, text: str, where: str):
        chat = GROUP if where == "group" else uid

        def go():
            r = self.tg.command(uid, text, chat)
            return {"ok": r.ok, "reply": r.text.replace(RLM, "")[:1500]}
        return self.act(uid, f"دستور {text} در {where}", go)

    def finding(self, uid: int, text: str):
        with LOCK:
            g = bot.GAMES.get(GROUP)
            where = f"{g.s.phase.value} روز {g.s.day}" if g else "-"
            with self.findings.open("a", encoding="utf-8") as f:
                f.write(f"\n- **{self.players.get(uid, uid)}** ({where}, {time.strftime('%H:%M:%S')}): {text}\n")
            self.log(f"\n🐞 **{self.players.get(uid, uid)} گزارش داد:** {text}")
        return {"ok": True}

    def summary(self) -> dict:
        with LOCK:
            return {"games_finished": self.games_done, "internal_errors": self.errors,
                    "harness_findings": [f["title"] for f in self.report.sorted()]}


def serve(live: Live, port: int) -> None:
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            u = urlparse(self.path)
            q = {k: v[0] for k, v in parse_qs(u.query).items()}
            uid = int(q.get("uid", 0) or 0)
            if u.path != "/summary" and uid not in live.players:
                return self._send({"error": "uid نامعتبر"}, 400)
            try:
                if u.path == "/view":
                    r = live.view(uid, int(q.get("n", 10)))
                elif u.path == "/wait":                  # تا پیامِ تازه یا تغییرِ کارت، حداکثر timeout ثانیه
                    since, deadline = int(q.get("since", 0)), time.time() + min(30, float(q.get("timeout", 20)))
                    snap = json.dumps(live.view(uid, 6), ensure_ascii=False)
                    while time.time() < deadline:
                        v = live.view(uid, 6)
                        if max((m["mid"] for m in v["messages"]), default=0) > since or \
                                json.dumps(v, ensure_ascii=False) != snap:
                            break
                        time.sleep(1)
                    r = live.view(uid, int(q.get("n", 10)))
                elif u.path == "/press":
                    r = live.press(uid, int(q["mid"]), int(q["i"]))
                elif u.path == "/say":
                    r = live.say(uid, q["text"])
                elif u.path == "/type":
                    r = live.type_dm(uid, q["text"])
                elif u.path == "/cmd":
                    r = live.cmd(uid, q["text"], q.get("where", "group"))
                elif u.path == "/report":
                    r = live.finding(uid, q["text"])
                elif u.path == "/summary":
                    r = live.summary()
                else:
                    r = {"error": "مسیرِ ناشناخته"}
            except KeyError as e:
                r = {"error": f"پارامترِ لازم نیامده: {e}"}
            self._send(r)

        def _send(self, obj, code=200):
            body = json.dumps(obj, ensure_ascii=False, indent=1).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="playtest.live")
    ap.add_argument("--players", required=True, help='"1:Host,2:سارا,..." — اولی میزبان است')
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--games", type=int, default=2)
    ap.add_argument("--night", type=int, default=75)
    ap.add_argument("--discuss", type=int, default=100)
    ap.add_argument("--vote", type=int, default=50)
    ap.add_argument("--morning", type=int, default=30)
    ap.add_argument("--jury", type=int, default=40)
    ap.add_argument("--grace", type=int, default=15)
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent / "live"))
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.WARNING)
    for k, v in (("شب", a.night), ("اتاق بازجویی", a.night), ("گفتگو", a.discuss), ("رای‌گیری", a.vote),
                 ("صبح", a.morning), ("هیئت منصفه", a.jury)):
        config.PHASE_SECONDS[k] = v
    engine.NIGHT_GRACE_SECONDS = config.NIGHT_GRACE_SECONDS = a.grace
    Path(a.out).mkdir(parents=True, exist_ok=True)
    db.reset(str(Path(a.out) / "live.db"))
    players = {int(u): n for u, n in (p.split(":", 1) for p in a.players.split(","))}
    live = Live(players, Path(a.out), a.games)

    def ticker():
        while True:
            time.sleep(1)
            live.tick()
    threading.Thread(target=ticker, daemon=True).start()
    print(f"میزِ زنده روی http://127.0.0.1:{a.port} — بازیکن‌ها: {players}", flush=True)
    serve(live, a.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
