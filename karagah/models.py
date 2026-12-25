"""مدل‌های پایه‌ی بازی «کارآگاه» — نسخه‌ی پیشرفته مافیا + معمای قتل."""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


class Align(str, Enum):
    KILLER = "قاتل‌ها"      # تیم قاتل
    CITY = "شهر"            # تیم شهروند/کارآگاه
    NEUTRAL = "خنثی"        # نقش‌های بی‌طرف (سپر بلا / پوشش قاتل)


class Custody(str, Enum):
    FREE = "آزاد"
    INTERROGATION = "بازجویی"   # ۱ شب
    TEMP_JAIL = "حبس موقت"      # ۲ شب
    LIFE_JAIL = "حبس ابد"       # حذف از بازی، بدون افشای نقش


class Phase(str, Enum):
    LOBBY = "لابی"
    NIGHT = "شب"
    MORNING = "صبح"             # اعلام جنازه + مدرک روز
    DISCUSSION = "گفتگو"
    VOTE = "رای‌گیری"
    INTERROGATION = "اتاق بازجویی"
    JURY = "هیئت منصفه"
    COURT = "دادگاه نهایی"
    END = "پایان"


@dataclass
class Player:
    uid: int
    name: str
    role: str = ""
    align: Align = Align.CITY
    alive: bool = True
    custody: Custody = Custody.FREE
    custody_nights: int = 0
    cleared: bool = False          # بازجو بی‌گناهی‌اش را تایید کرده
    jury_used: bool = False
    stress: int = 0                # ۰..۱۰۰ — روی دیالوگ قانون‌محور اثر می‌گذارد
    trust: int = 50
    suspicion: int = 0
    secrets: List[str] = field(default_factory=list)
    knows: List[str] = field(default_factory=list)   # اطلاعات اختصاصی نقش
    notes: List[str] = field(default_factory=list)
    xp: int = 0
    coins: int = 0
    will: str = ""                              # ایده ۵: وصیت‌نامه
    private_notes: List[str] = field(default_factory=list)   # ایده ۹
    qa: Dict[str, str] = field(default_factory=dict)         # ایده ۱۳: تناقض‌یاب
    hunter_target: Optional[int] = None                      # ایده ۱۵: هدف شلیک آخر
    role_assigned: str = ""
    ready: bool = False            # بهبود ۲: پیویِ ربات را باز کرده و آماده است
    missed: int = 0                # بهبود ۷: شب‌هایی که هیچ اکشنی نداده
    self_saved: bool = False       # نسخه ۴: پزشک فقط یک بار خودش را نجات می‌دهد
    notes_pushed: int = 0          # نسخه ۴: چند یادداشت به پیوی فرستاده شده
    traits: Dict[str, str] = field(default_factory=dict)   # نسخه ۵: پرونده‌ی ظاهریِ عمومی

    @property
    def in_game(self) -> bool:
        return self.alive and self.custody != Custody.LIFE_JAIL

    @property
    def can_speak(self) -> bool:
        return self.in_game and self.custody != Custody.TEMP_JAIL

    @property
    def can_vote(self) -> bool:
        return self.can_speak and self.custody != Custody.INTERROGATION

    @property
    def free(self) -> bool:
        """در بازی و بیرون از بازداشت — فقط او می‌تواند اکشن بزند یا حکم بدهد."""
        return self.in_game and self.custody is Custody.FREE


@dataclass
class Evidence:
    code: str
    title: str
    kind: str
    interpretations: List[str]
    points_to: Optional[int] = None    # uid واقعی (مخفی)
    misleading: bool = False


@dataclass
class Case:
    cid: int
    title: str
    victim: str
    place: str
    weapon: str
    motive: str
    timeline: List[str]
    evidence: List[Dict]
    twist: str
    difficulty: int


@dataclass
class GameState:
    chat_id: int
    phase: Phase = Phase.LOBBY
    day: int = 0
    case: Optional[Case] = None
    players: Dict[int, Player] = field(default_factory=dict)
    votes: Dict[int, int] = field(default_factory=dict)          # voter -> target
    jury_votes: Dict[int, bool] = field(default_factory=dict)
    officer_uid: Optional[int] = None
    suspect_uid: Optional[int] = None       # کسی که در بازجویی است
    pending_jail: List[int] = field(default_factory=list)        # حبس موقتی‌ها
    revealed_evidence: List[str] = field(default_factory=list)
    log: List[str] = field(default_factory=list)
    night_actions: Dict[str, int] = field(default_factory=dict)
    winner: Optional[str] = None
    jury_requests: Dict[int, set] = field(default_factory=dict)
    deadline: Optional[float] = None            # ایده ۱: تایمر فاز
    night_event: str = ""                       # ایده ۴: رویداد شبانه
    fate_pair: Optional[tuple] = None           # ایده ۸: زوج سرنوشت
    sos_used: bool = False                      # ایده ۶: رای اضطراری شهر
    sos_votes: Dict[int, set] = field(default_factory=dict)
    lab_queue: Dict[str, int] = field(default_factory=dict)  # ایده ۱۰: آزمایشگاه
    interp_votes: Dict[str, Dict[int, int]] = field(default_factory=dict)  # ایده ۱۱
    defense_text: str = ""                      # ایده ۲: آخرین دفاع
    vote_history: List[tuple] = field(default_factory=list)  # ایده ۱۶: دقت رای
    vote_anon: bool = True                      # ایده ۲۳
    mvp: Optional[int] = None                   # ایده ۱۷
    tie_break: bool = False                     # ایده ۲۰: مرگ ناگهانی
    _protect_prev: Optional[int] = None         # ایده ۱۱: هدف نجاتِ شب قبل
    poison_queue: Dict[int, int] = field(default_factory=dict)   # uid → روزِ مرگ با سم
    framed: Dict[int, int] = field(default_factory=dict)         # uid → روزِ پاپوش‌دوزی
    hidden: List[int] = field(default_factory=list)              # مخفی‌شده‌های قاچاقچی
    traces: List[str] = field(default_factory=list)   # بهبود ۵: ردِ برخاسته از اکشنِ واقعی
    win_reason: str = ""                              # بهبود ۶: چرا این تیم برد
    paused: bool = False                        # بهبود ۷: بازی موقتاً متوقف
    paused_left: Optional[int] = None            # ثانیه‌های باقی‌ماندهی فاز هنگام توقف
    phase_before_jury: Optional[Phase] = None    # بعد از هیئت منصفه به همین فاز برگرد
    finalized: bool = False                     # نتیجه یک‌بار ثبت شد؛ دوباره XP نده
    # ── نسخه ۴ ──
    scenario: str = "classic"                   # سناریوی میز (roles.SCENARIOS)
    tie_leaders: List[int] = field(default_factory=list)   # دور دوم رای فقط بین این‌ها
    inv_prev: Dict[int, int] = field(default_factory=dict)  # کارآگاه → هدفِ شب قبل
    kill_heir: Optional[int] = None             # عضو تیم قاتل که چاقو به او رسیده
    auto_jury: bool = False                     # هیئت منصفه به‌جای بازجوی غایب
    questions: Dict[int, str] = field(default_factory=dict)  # متهم → آخرین پرسشِ بی‌جواب
    goat_jailed_alive: bool = False             # سپر بلا زنده حبس ابد گرفت
    # ── نسخه ۵: سرنخ‌ها ──
    clues: List[dict] = field(default_factory=list)          # karagah/clues.py
    poison_by: Dict[int, int] = field(default_factory=dict)  # هدفِ سم → سم‌ساز
    lab_day: int = 0                                         # آخرین روزی که آزمایشگاه نمونه گرفت
    # ── نسخه ۶: صحنه‌ها (karagah/scenes.py) ──
    scene_log: Dict[str, List[str]] = field(default_factory=dict)   # مکان → جزئیاتی که تا حالا دیده شده
    scene_today: Dict[str, str] = field(default_factory=dict)       # مکان/جزئیاتِ امشب
    # ── نسخه ۷: شبِ منتظرِ همه ──
    grace_day: int = -1                          # روزی که فرصتِ اضافه‌ی شب داده شد
    # ── نسخه ۸: نگه‌داری طولانی (soak) ──
    touched: float = 0.0                         # آخرین فعالیت روی این میز
    ended_at: float = 0.0                        # زمانِ پایان (برای پاک‌سازیِ میزهای تمام‌شده)
    # ── نسخه ۱۱ ──
    ready_vote: List[int] = field(default_factory=list)      # «✋ آماده‌ی رای‌ام» در گفتگوی امروز
    last_votes: Dict[int, int] = field(default_factory=dict) # رای‌های آخرین رای‌گیریِ بسته‌شده (رای‌دهنده → هدف، ۰ = ممتنع)
    salt: Optional[int] = None          # دانه‌ی تصادفیِ همین بازی؛ None = اسنپ‌شاتِ قدیمی (شناسه‌ی گروه)

    def alive_players(self) -> List[Player]:
        return [p for p in self.players.values() if p.in_game]

    def by_align(self, a: Align) -> List[Player]:
        return [p for p in self.alive_players() if p.align == a]
