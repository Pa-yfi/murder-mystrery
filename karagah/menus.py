"""همه‌ی فرمان‌ها به‌صورت دکمه — هیچ بازیکنی نباید دستور تایپ کند.

قاعده‌ی کلی: هر هندلری که آرگومان می‌خواهد، *بدون* آرگومان فهرست دکمه‌ها را
نشان می‌دهد. مثلاً به‌جای تایپ «lab E2» دکمه‌ی «🧪 مدرک E2» را می‌زنی.

GROUPS تنها سرچشمه‌ی دکمه‌هاست و REACHES می‌گوید هر دکمه به کدام اندپوینت‌ها
می‌رسد؛ تست از روی همین دو تا ثابت می‌کند هیچ فرمانی بدون دکمه نمانده است.
"""
from __future__ import annotations
from typing import Dict, List, Tuple

from .models import Custody, GameState, Phase
from .roles import ROLES
from .theme import DIV

BACK = ("🔙 بازگشت", "commands")
HOME = ("🏠 منو", "menu")          # همان ui.HOME


def kb(rows: List[List[tuple]]) -> Dict:
    from .ui import kb as _kb                  # یک سازنده برای همه‌ی کیبوردها (با رنگ)
    return _kb(rows)


def _pairs(items: List[tuple]) -> List[List[tuple]]:
    """دو دکمه در هر سطر — روی موبایل خواناتر است."""
    return [items[i:i + 2] for i in range(0, len(items), 2)]


# ── گروه‌های دکمه: (کلید، عنوان، دکمه‌ها) ─────────────────────────────
GROUPS: List[Tuple[str, str, List[tuple]]] = [
    ("play", "🎮 بازی", [
        ("🎮 بازی جدید", "new"), ("⚡ بلیتز", "blitz"),
        ("🙋 ورود به لابی", "join"), ("🚪 خروج از لابی", "leave"),
        ("✅ آماده‌ام", "ready"), ("🎬 شروع بازی", "startgame"),
        ("🎭 سناریو", "scenario"),
        ("🔐 نقش من", "myrole"), ("🖼️ کارت نقش", "rolecard"),
        ("🎯 توانایی‌های من", "abilities"), ("🌙 اکشن شبانه", "act"),
        ("🙅 امشب کاری نمی‌کنم", "pass"),
        ("🌅 پایان شب", "dawn"), ("💬 گفتگو", "discuss"),
        ("✋ آماده‌ی رای‌ام", "readyvote"),
        ("🗳️ رای‌گیری", "vote"), ("📊 بستن رای‌گیری", "closevote"),
        ("🤫 پیام به هم‌تیمی", "team"),
        ("📋 داشبورد", "dashboard"), ("🏙️ وضعیت شهر", "status"),
        ("🏁 پایان و افشا", "end"),
    ]),
    ("interro", "🔦 بازجویی و دادگاه", [
        ("🔦 سرنخ‌ها", "hints"), ("💬 پرسش از متهم", "ask"),
        ("🗣️ جواب به بازجو", "answer"),
        ("⚖️ حکم بازجو", "verdict"), ("🕊️ آزادی زندانی قبلی", "clear"),
        ("🛡️ دفاع من", "defense"), ("⚖️ هیئت منصفه", "jury"),
        ("📊 نتیجه‌ی هیئت", "closejury"), ("🚨 رای اضطراری", "sos"),
    ]),
    ("clues", "🔎 مدارک و دفترچه", [
        ("🗂️ پرونده و مظنونان", "board"), ("🧪 آزمایشگاه", "lab"),
        ("👍👎 باورش داری؟", "interp"), ("🔍 راستی‌آزمایی سرنخ", "expose"),
        ("📝 یادداشت تازه", "note"),
        ("📓 دفترچه‌ی من", "notes"), ("📜 وصیت‌نامه", "will"),
        ("🏹 هدف شلیک آخر", "hunter"),
    ]),
    ("progress", "🏆 پیشرفت", [
        ("📊 پروفایل", "profile"), ("🏆 برترین‌ها", "top"),
        ("🌍 لیگ گروه‌ها", "league"), ("📅 فصل", "season"),
        ("🎯 ماموریت‌ها", "missions"), ("🏅 دستاوردها", "achv"),
    ]),
    ("table", "⚙️ میز و میزبانی", [
        ("🎲 انتخاب میز", "table"),
        ("📺 تماشاچی", "spectate"), ("🕶️ ناشناس/علنی", "voteanon"),
        ("🔁 دور دوباره", "rematch"), ("⏰ یادآوری", "remind"),
        ("⏸️ توقف بازی", "pause"), ("▶️ ادامه‌ی بازی", "resume"),
        ("👑 انتقال میزبانی", "host"), ("⏳ بررسی تایمر", "tick"),
    ]),
    ("guide", "📚 راهنما", [
        ("📖 قوانین", "help"), ("🎭 کاتالوگ نقش‌ها", "roles"),
        ("🎓 آموزش", "tutorial"), ("🔗 دعوت دوستان", "share"),
        ("📨 لینک دعوت", "sharelink"), ("🏠 منوی اصلی", "menu"),
    ]),
    ("admin", "🛠️ ادمین", [
        ("🛠️ پنل ادمین", "admin"), ("🎲 بازی‌های فعال", "admin_games"),
        ("👤 کاربران", "admin_users"), ("📈 آمار کلی", "admin_stats"),
        ("📊 تعادل نقش‌ها", "balance"), ("🚫 مسدودسازی", "admin_ban"),
    ]),
]

# اندپوینت‌هایی که دکمه‌ی مستقیم ندارند ولی از دل یک دکمه‌ی دیگر باز می‌شوند
REACHES: Dict[str, str] = {
    "castvote": "vote",        # vote_kb یک دکمه به ازای هر بازیکن می‌سازد
    "juryvote": "jury",        # jury_kb: تبرئه / ادامه
    "night": "act",            # نام قدیمی همان پنل اکشن
    "roleinfo": "roles",       # کاتالوگ نقش‌ها → کارت هر نقش
    "commands": "menu",        # دکمه‌ی «🎛️ همه‌ی دکمه‌ها» روی منوی اصلی
    "group": "commands",       # صفحه‌ی هر گروه
    "start": "menu",           # ورودی دیپ‌لینک
    "back": "menu",
    "cancel": "commands",
    "fullmenu": "menu",        # وسط بازی «🏠» پنل بازیِ جاری را می‌دهد؛ «🏠 منوی کامل» زیرش است
}


def all_buttons() -> List[str]:
    return [cb for _k, _t, items in GROUPS for _label, cb in items]


def commands_menu(admin: bool = False) -> Dict:
    rows = [[(title, f"group:{key}")] for key, title, _items in GROUPS if admin or key != "admin"]
    return kb(rows + [[HOME]])


def commands_screen() -> str:
    return ("🎛️ *همه‌ی دکمه‌ها*\n" + DIV +
            "\nهیچ دستوری لازم نیست تایپ کنی؛ یک دسته را باز کن."
            "\nهر دکمه‌ای که ورودی بخواهد، خودش فهرست انتخاب‌ها را نشان می‌دهد.")


def group_kb(key: str, g=None, uid: int = 0) -> Dict:
    """دسته‌ای از «همه‌ی دکمه‌ها». با بازیِ جاری فقط دکمه‌هایی که برای این بازیکن همین حالا معنا دارند
    (یافته‌ی ۵ از ۶ بازیکنِ AI: مرده‌ها «ورود به لابی»، «پایان شب» و پنلِ حکم را هم می‌دیدند)."""
    items = next(items for k, _t, items in GROUPS if k == key)
    if g is not None:
        items = [it for it in items if relevant(it[1], g, uid)] or items[:0]
    return kb(_pairs(items) + [[BACK, HOME]])


_LOBBY_ONLY = {"join", "leave", "ready", "startgame", "scenario"}
_TABLE_START = {"new", "blitz"}


def relevant(cb: str, g, uid: int) -> bool:
    """آیا این دکمه برای این بازیکن در این لحظه کاری می‌کند؟ (فیلترِ نمایش؛ قاعده‌ها همچنان در موتور)"""
    s = g.s
    ph = s.phase
    p = s.players.get(uid)
    live = ph not in (Phase.LOBBY, Phase.END)
    night = ph in (Phase.NIGHT, Phase.INTERROGATION)
    if cb in _LOBBY_ONLY:
        return ph is Phase.LOBBY
    if cb in _TABLE_START or cb in ("rematch",):
        return not live or uid == g.owner
    if cb == "end":
        return ph is Phase.END
    if not live:
        return cb not in {"act", "pass", "dawn", "discuss", "readyvote", "vote", "closevote", "hints", "ask",
                          "answer", "verdict", "clear", "defense", "jury", "closejury", "sos", "team", "expose",
                          "hunter", "lab", "interp", "will", "note", "pause", "resume", "host", "voteanon"}
    in_game = bool(p and p.in_game)
    officer = uid == s.officer_uid
    if cb in ("act", "pass"):
        return night and in_game
    if cb == "dawn":
        return False                                   # شب را تصمیمِ همه یا مهلت می‌بندد
    if cb == "discuss":
        return ph is Phase.MORNING
    if cb in ("readyvote",):
        return ph is Phase.DISCUSSION and bool(p and p.can_vote)
    if cb == "vote":
        return ph is Phase.DISCUSSION and uid == g.owner
    if cb == "closevote":
        return ph is Phase.VOTE and uid == g.owner
    if cb in ("hints", "ask"):
        return officer and s.suspect_uid is not None and in_game
    if cb in ("answer", "defense"):
        return uid == s.suspect_uid
    if cb in ("verdict", "clear"):
        return officer and ph is Phase.MORNING
    if cb == "jury":
        return ph is Phase.MORNING and s.suspect_uid is not None and bool(p and p.can_vote)
    if cb == "closejury":
        return ph is Phase.JURY
    if cb == "sos":
        return not night and bool(p and p.can_vote)
    if cb == "team":
        return bool(g.teammates(uid))
    if cb == "expose":
        return night and bool(p and p.role == "کارآگاه" and p.free)
    if cb == "hunter":
        return bool(p and p.role == "شکارچی" and in_game)
    if cb in ("will", "note", "lab", "interp", "myrole", "rolecard", "abilities"):
        return in_game or cb in ("myrole", "rolecard", "abilities")
    if cb in ("pause", "resume", "host", "voteanon"):
        return uid == g.owner
    return True


def group_title(key: str) -> str:
    return next(t for k, t, _i in GROUPS if k == key)


# ── کاتالوگ نقش‌ها: یک دکمه برای هر نقش ───────────────────────────────
ROLE_NAMES: List[str] = list(ROLES)

ABILITY_FA = {
    "kill": "🔪 هر شب یک نفر را هدف می‌گیرد",
    "investigate": "🕵️ هر شب هویت تیمی یک نفر را استعلام می‌کند",
    "protect": "💉 هر شب از یک نفر محافظت می‌کند",
    "watch": "🛡️ هر شب تعداد ملاقات‌های یک نفر را می‌شمارد",
    "poison": "☠️ هدفش دو شب بعد می‌میرد، مگر پزشک برسد",
    "frame": "🧤 روی یک نفر اثر انگشت جعلی می‌گذارد",
    "spy": "📞 می‌فهمد بازجو سراغ چه کسی رفته",
    "hide": "🚬 یک نفر را از دید کارآگاه و نگهبان پنهان می‌کند",
    "autopsy": "🧪 اصالت مدرک امشب را زودتر می‌بیند",
    "reveal": "📰 یک مدرک اضافه برای کل شهر رو می‌کند",
    "hunter": "🏹 هنگام مرگ یا حبس ابد، یک نفر را با خود می‌برد",
    "": "🌙 اکشن شبانه ندارد",
}


def roles_kb() -> Dict:
    items = [(f"{ROLES[n].emoji} {n}", f"roleinfo:{i}") for i, n in enumerate(ROLE_NAMES)]
    return kb(_pairs(items) + [[BACK, HOME]])


def role_detail(name: str) -> str:
    from .roles import SCENARIOS
    r = ROLES[name]
    where = []
    for _k, (sname, _d, comps) in SCENARIOS.items():
        ns = [n for n, roles in comps.items() if name in roles]
        if ns:
            where.append(f"{sname} ({min(ns)}–{max(ns)} نفر)" if len(ns) > 1 else f"{sname} ({ns[0]} نفر)")
    return (f"{r.emoji} *{r.name}*\n" + DIV +
            f"\n🎯 تیم: {r.align.value}"
            f"\n🌙 کار شبانه: {ABILITY_FA.get(r.ability, r.ability)}"
            f"\n📜 {r.desc}"
            + (f"\n🏆 شرط برد: {r.goal}" if r.goal else "")
            + (f"\n🃏 در سناریو: {'، '.join(where)}" if where else ""))


def role_detail_kb() -> Dict:
    return kb([[("🎭 بقیه‌ی نقش‌ها", "roles")], [BACK, HOME]])


# ── «الان چه کارهایی از من برمی‌آید؟» ─────────────────────────────────
def abilities_text(g, p) -> str:
    s: GameState = g.s
    r = ROLES[p.role] if p.role else None
    lines: List[str] = []
    if r is None:
        return "🎭 هنوز نقشی نگرفته‌ای؛ بازی شروع نشده."
    ab = g.ability_of(p)
    lines.append(f"{r.emoji} *{r.name}* — تیم {r.align.value}")
    lines.append(f"🌙 کار شبانه: {ABILITY_FA.get(ab, ab)}"
                 + (" (جانشین قاتل)" if ab != r.ability else ""))
    lines.append(DIV)

    if p.custody is Custody.LIFE_JAIL or not p.alive:
        lines.append(("💀" if not p.alive else "⛓️") + " از بازی بیرونی؛ فقط تماشا.")
        return "\n".join(lines)
    if p.custody is Custody.TEMP_JAIL:
        lines.append("🔒 در حبس موقتی: نه اکشن شبانه، نه رای، نه حرف.")
        return "\n".join(lines)

    now: List[str] = []
    if s.phase in (Phase.NIGHT, Phase.INTERROGATION):
        if p.custody is Custody.INTERROGATION:
            now.append("🔦 امشب در اتاق بازجویی‌ای — اکشن شبانه نداری.")
            now.append("🛡️ می‌توانی «دفاع من» را بفرستی.")
        elif ab and ab != "hunter":
            now.append("🌙 «اکشن شبانه» را بزن و هدفت را انتخاب کن.")
        else:
            now.append("😴 امشب کاری از تو برنمی‌آید؛ صبح بحث کن.")
        if ab == "hunter":
            now.append("🏹 «هدف شلیک آخر» را از قبل مشخص کن.")
        if p.role == "کارآگاه":
            now.append("🔍 به‌جای استعلام می‌توانی اصالت یک مدرک را بسنجی.")
    elif s.phase is Phase.VOTE:
        now.append("🗳️ رای بده — یا ممتنع.")
    elif s.phase is Phase.JURY:
        now.append("⚖️ در هیئت منصفه رای بده: تبرئه یا ادامه.")
    elif s.phase is Phase.MORNING:
        if s.suspect_uid == p.uid:
            now.append("🛡️ متهمی: «دفاع من» را بفرست.")
        if p.uid == s.officer_uid and s.suspect_uid is not None and g.officer_can_judge():
            now.append("⚖️ بازجویی: سرنخ بگیر، بپرس، حکم بده.")
        if s.suspect_uid is not None:
            need = "به‌تنهایی" if p.role == "وکیل" else "با یک نفر دیگر"
            now.append(f"⚖️ می‌توانی {need} هیئت منصفه بخواهی.")
        if s.suspect_uid is None:
            now.append("💬 «گفتگو» را باز کنید.")
    elif s.phase is Phase.DISCUSSION:
        now.append("💬 بحث کن، بعد «رای‌گیری».")
    if p.uid == s.officer_uid:
        now.append("🔦 تو بازجویی؛ حکم حبس موقت با توست.")
    if p.uid == g.owner:
        now.append("👑 میزبانی: شروع بازی." if s.phase is Phase.LOBBY
                   else "👑 میزبانی: توقف/ادامه و انتقال میزبانی.")

    lines.append("*همین حالا:*")
    lines += [f"  • {x}" for x in now]
    lines.append(DIV)
    lines.append("همیشه در دسترس: 📓 دفترچه · 📝 یادداشت · 📜 وصیت‌نامه · 🧪 آزمایشگاه")
    return "\n".join(lines)


def abilities_kb(g, p) -> Dict:
    rows: List[List[tuple]] = []
    ab = g.ability_of(p) if p.role else ""
    if ab and ab != "hunter":
        rows.append([("🌙 اکشن شبانه", "act")])
    if ab == "hunter":
        rows.append([("🏹 هدف شلیک آخر", "hunter")])
    rows.append([("📓 دفترچه", "notes"), ("🔐 نقش من", "myrole")])
    rows.append([("🎛️ همه‌ی دکمه‌ها", "commands"), HOME])
    return kb(rows)


# ── انتخابگرها: به‌جای تایپ آرگومان ───────────────────────────────────
def evidence_kb(s: GameState, cmd: str) -> Dict:
    """دکمه‌ی هر سرنخ برای lab / expose / interp — تاییدشده‌ها برای lab/interp نمی‌آیند."""
    from .clues import STATUS_ICON
    items = []
    for c in s.clues:
        if cmd in ("lab", "interp") and c["verified"] is not None:
            continue
        if cmd == "lab" and c["code"] in (getattr(s, "lab_queue", None) or {}):
            continue                                   # همین حالا در آزمایشگاه است
        from .clues import TRAITS
        emo, nm, _vals = TRAITS.get(c["trait"], ("🔎", c["trait"], []))[:3]
        short = f"{emo} {nm}: {c['value']}"             # کوتاه تا روی موبایل بریده نشود
        items.append((f"{STATUS_ICON[c['verified']]} {c['code']} · {short}", f"{cmd}:{c['code']}"))
    if not items:
        return kb([[("— سرنخِ بازی نمانده —", "board")], [("🗂️ پرونده", "board")], [BACK, HOME]])
    return kb([[i] for i in items] + [[("🗂️ پرونده", "board")], [BACK, HOME]])


def interp_kb(c: Dict) -> Dict:
    return kb([[("👍 راست است", f"interp:{c['code']}:1"), ("👎 کاشته/دروغ است", f"interp:{c['code']}:0")],
               [("🧪 بفرست آزمایشگاه", f"lab:{c['code']}")],
               [("🔎 سرنخ دیگر", "interp"), ("🗂️ پرونده", "board")], [BACK, HOME]])


def player_kb(s: GameState, cmd: str, exclude=(), only_custody=None) -> Dict:
    """دکمه‌ی هر بازیکن برای sos / clear / host / hunter …"""
    items = []
    for p in s.players.values():
        if p.uid in exclude:
            continue
        if only_custody is not None and p.custody is not only_custody:
            continue
        if only_custody is None and not p.in_game:
            continue
        items.append((f"👤 {p.name}", f"{cmd}:{p.uid}"))
    if not items:
        return kb([[BACK, HOME]])                 # «کسی در دسترس نیست» در متن؛ دکمه‌ی بی‌ربط نه
    return kb(_pairs(items) + [[BACK, HOME]])


def verdict_kb(s: GameState) -> Dict:
    """آیدی متهم در callback می‌ماند (verdict:<uid>:<x>) تا دکمه‌ی کهنه روی متهمِ تازه اجرا نشود."""
    uid = s.suspect_uid
    sus = s.players[uid].name if uid is not None else "—"
    return kb([[(f"🔒 حبس موقت برای {sus}", f"verdict:{uid}:1")],
               [(f"🔓 تایید بی‌گناهی {sus}", f"verdict:{uid}:0")],
               [("🔦 سرنخ‌ها", "hints"), ("💬 پرسش", "ask")],
               [BACK, HOME]])


def users_kb(rows, cmd: str) -> Dict:
    items = [(f"👤 {r['name']}", f"{cmd}:{r['uid']}") for r in rows[:20]]
    if not items:
        return kb([[("— کاربری نیست —", "admin")], [BACK, HOME]])
    return kb(_pairs(items) + [[BACK, HOME]])


# ── ورودی متنی: تنها جایی که تایپ لازم است ───────────────────────────
PROMPTS = {
    "note": ("📝 *یادداشت تازه*", "متن یادداشتت را همین حالا بفرست."),
    "will": ("📜 *وصیت‌نامه*", "متن وصیتت را بفرست؛ اگر کشته شوی صبح خوانده می‌شود."),
    "ask": ("💬 *پرسش از متهم*", "سؤالت را بفرست تا از متهم پرسیده شود."),
    "defense": ("🛡️ *دفاع تو*", "متن دفاعت را بفرست؛ در گروه اعلام می‌شود."),
    "answer": ("🗣️ *جواب به بازجو*", "جوابت را بفرست؛ فقط بازجو آن را می‌بیند."),
    "team": ("🤫 *پیام به هم‌تیمی*", "پیامت را بفرست؛ فقط هم‌تیمی‌های زنده‌ات آن را در پیوی می‌بینند."),
}


def prompt_text(cmd: str) -> str:
    title, body = PROMPTS[cmd]
    return f"{title}\n{DIV}\n{body}\n\n(برای انصراف «✖️ بی‌خیال» را بزن.)"


def prompt_kb() -> Dict:
    return kb([[("✖️ بی‌خیال", "cancel")], [BACK, HOME]])
