"""ابزارِ بازیکنِ هوش مصنوعی برای میزِ زنده (playtest.live).

    python3 playtest/live_cli.py --uid 2 view            # گروه + پیویِ خودت، با دکمه‌ها
    python3 playtest/live_cli.py --uid 2 wait 37         # صبر تا پیامِ تازه‌تر از #37 (حداکثر ۲۵ ثانیه)
    python3 playtest/live_cli.py --uid 2 press 41 0      # دکمه‌ی شماره‌ی ۰ روی پیامِ #41
    python3 playtest/live_cli.py --uid 2 say "من دیشب خواب بودم"    # نوشتن در گروه
    python3 playtest/live_cli.py --uid 2 type "دیشب کجا بودی؟"      # جواب به پرسشِ ربات در پیوی
    python3 playtest/live_cli.py --uid 1 cmd /new group  # دستور (مثلاً /new در گروه، /start در پیوی)
    python3 playtest/live_cli.py --uid 2 report "دکمه‌ی X خطا داد"   # گزارشِ باگ یا گیج‌کنندگی
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request


def call(path: str, **q) -> dict:
    port = os.environ.get("LIVE_PORT", "8765")
    url = f"http://127.0.0.1:{port}/{path}?" + urllib.parse.urlencode(q)
    with urllib.request.urlopen(url, timeout=40) as r:
        return json.loads(r.read().decode())


def show(v: dict) -> None:
    if "messages" not in v:
        print(json.dumps(v, ensure_ascii=False, indent=1))
        return
    left = v.get("seconds_left")
    print(f"تو: {v['you']} (uid {v['uid']}) | فاز: {v['phase']} روز {v['day']} | "
          f"ثانیه‌ی باقی‌مانده: {left} | بازی‌های تمام‌شده: {v['games_finished']}/{v['games_wanted']}"
          + (" | ✅ سری تمام شد" if v.get("series_over") else ""))
    if v.get("your_recent_popups"):
        print("پیام‌های شناورِ اخیرِ تو:", " / ".join(v["your_recent_popups"]))
    for m in v["messages"]:
        print(f"\n──── #{m['mid']} [{'گروه' if m['where'] == 'group' else 'پیویِ تو'}] {m.get('from', '')} ────")
        print(m["text"])
        for b in m["buttons"]:
            print(f"   [{b['i']}] {b['text']}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--uid", type=int, required=True)
    ap.add_argument("action", choices=["view", "wait", "press", "say", "type", "cmd", "report", "summary"])
    ap.add_argument("args", nargs="*")
    a = ap.parse_args()
    if a.action == "view":
        show(call("view", uid=a.uid, n=a.args[0] if a.args else 10))
    elif a.action == "wait":
        show(call("wait", uid=a.uid, since=a.args[0] if a.args else 0, timeout=25))
    elif a.action == "press":
        print(json.dumps(call("press", uid=a.uid, mid=a.args[0], i=a.args[1]), ensure_ascii=False, indent=1))
    elif a.action in ("say", "type", "report"):
        print(json.dumps(call(a.action, uid=a.uid, text=" ".join(a.args)), ensure_ascii=False, indent=1))
    elif a.action == "cmd":
        print(json.dumps(call("cmd", uid=a.uid, text=a.args[0], where=a.args[1] if len(a.args) > 1 else "group"),
                         ensure_ascii=False, indent=1))
    elif a.action == "summary":
        print(json.dumps(call("summary", uid=a.uid), ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
