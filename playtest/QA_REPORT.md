# 🧪 گزارش QA — همه‌ی گونه‌های آزمونِ بازی

حالت: **سریع (--quick)** · نتیجه: **✅ همه سبز**

اجرای دوباره: `python -m playtest.qa` (سریع، چند دقیقه) یا `python -m playtest.qa --full`.
محیط: پایتون 3.13.18 روی linux؛ CI همین را روی ۳.۱۰ تا ۳.۱۳ اجرا می‌کند (`.github/workflows/ci.yml`).

| گونه‌ی آزمون | نتیجه | زمان (ث) | خلاصه |
|---|---|---|---|
| Unit & Integration | ✅ | 7.5 | pytest: 439 passed, 1 skipped, 3 warnings in 7.05s |
| Smoke & Sanity | ✅ | 0.24 | modules: 17 |
| Functional & Gameplay | ✅ | 2.19 | games: 21 |
| Regression (chaos players) | ✅ | 1.96 | chaos_games_finished: 21/21 |
| Performance | ✅ | 13.01 | handle_calls: 3279 |
| Soak / Longevity | ✅ | 57.17 | games_per_run: 300 |
| Network & Multiplayer | ✅ | 1.22 | concurrent_vote_calls: 6000 |
| Platform & Compatibility | ✅ | 1.71 | messages_checked: 2082 |
| Automated gameplay & balance | ✅ | 23.97 | games: 1260 |
| Localization & I18n | ✅ | 0.66 | messages_scanned: 1706 |
| Playtest & UX | ✅ | 1.21 | presses_total: 2533 |

## ✅ Unit & Integration
_pytest: منطقِ خالص (واحد) + ربات/موتور/SQLite/آداپتور با هم (یکپارچگی)_

- **pytest:** 439 passed, 1 skipped, 3 warnings in 7.05s
- **tests_passed:** 439
- **test_files:** 23

## ✅ Smoke & Sanity
_دود: import، ساختِ برنامه، همه‌ی اندپوینت‌ها، یک بازی، ذخیره/بازیابی_

- **modules:** 17
- **telegram_handlers:** 79
- **endpoints_checked:** 75
- **smoke_game:** killers در 2 روز
- **snapshot_bytes:** 9920

## ✅ Functional & Gameplay
_agentهایی که Markdownها را خوانده‌اند و فقط با دکمه بازی می‌کنند؛ داورِ مستقل_

- **games:** 21
- **button_presses:** 4278
- **referee_checks_passed:** 1804
- **referee_findings:** 0

## ✅ Regression (chaos players)
_بازیکن‌های شلوغ‌کار: هر دکمه در هر لحظه، /start وسط بازی، پرشِ ساعت_

- **chaos_games_finished:** 21/21

## ✅ Performance
_کارایی: تأخیرِ هر تپ، دورِ تایمر با ۲۰۰ میز، اسنپ‌شات_

- **handle_calls:** 3279
- **handle_ms_p50/p95/p99:** 0.22 / 0.93 / 1.31
- **slowest_cmds_p99_ms:** startgame 1.5, act 1.4, closevote 1.2, pass 1.1, vote 0.5
- **handle_ms_on_disk_p50/p95/p99:** 2.49 / 5.60 / 8.90
- **db_file_kb:** 272.0
- **timer_round_200_tables_s:** 0.027
- **timer_round_200_tables_on_disk_s:** 0.005
- **snapshot_kb:** 19.7
- **snapshot_save_ms:** 0.07
- **board_render_ms:** 0.13
- **board_chars:** 2406

## ✅ Soak / Longevity
_ماندگاری: هزاران بازی در یک پروسه، با و بدون پاک‌سازی_

- **games_per_run:** 300
- **without_gc: MB / GAMES / _LAST_CALL / snapshots:** 12.9 / 300 / 6970 / 300
- **with_gc: MB / GAMES / _LAST_CALL / snapshots:** 2.0 / 50 / 7 / 50
- **peak_growth_second_vs_first_half (with gc):** 1%
- **leak_per_game_without_gc_KB:** 44.1
- **memory_curve_MB (with gc):** 1.2 → 0.4 → 1.6 → 0.8 → 2.0 → 1.3 → 0.5 → 1.7 → 0.8 → 2.0

**مشاهده‌ها:**
- بدون پاک‌سازی (قبل از نسخه ۸) هر بازیِ تمام‌شده، قفلش، ورودی‌های نرخ‌محدودساز و اسنپ‌شاتش برای همیشه می‌ماند — حافظه خطی رشد می‌کرد و بعد از ری‌استارت همه‌ی بازی‌های قدیمی دوباره بار می‌شدند.

## ✅ Network & Multiplayer
_هم‌روندی، خرابیِ تلگرام/شبکه، callbackِ تکراری، فازینگِ ضدتقلب، میزبانِ غایب_

- **concurrent_vote_calls:** 6000
- **concurrent_dawn_calls:** 480
- **long_message_chunks:** 7
- **failure_scenarios_survived:** 8
- **host_gone_game:** قاتل‌ها 🔪 در 2 روز
- **fuzz_calls:** 4320

## ✅ Platform & Compatibility
_سقف‌های Bot API، Markdown، ری‌استارت در هر فاز، ارتقای گروه، توقف/ادامه_

- **messages_checked:** 2082
- **longest_message_chars:** 2555
- **messages_over_4096 (sent in chunks):** 0
- **distinct_callback_data / max_bytes:** 156 / 16
- **markdown_unbalanced:** 0
- **longest_board_chars (12 long chaos games):** 2897
- **hostile_text_messages:** 21
- **restart_ok_in_phases:** اتاق بازجویی، رای‌گیری، شب، صبح، هیئت منصفه، گفتگو

## ✅ Automated gameplay & balance
_هزاران بازیِ ربات‌ها؛ نرخ برد با فاصله‌ی اطمینان ۹۵٪_

- **games:** 1260
- **internal_errors:** 0
- **unfinished (day cap):** 0
**balance_table:**

| سناریو | نفر | شهر (۹۵٪ CI) | قاتل‌ها | جانی | سپر بلا | میانگین روز |
|---|---|---|---|---|---|---|
| classic | 4 | 92% (82–96) | 8% | 0% | 0% | 3.9 |
| classic | 5 | 90% (80–95) | 10% | 0% | 0% | 4.2 |
| classic | 6 | 80% (68–88) | 0% | 0% | 20% | 4.3 |
| classic | 7 | 20% (12–32) | 80% | 0% | 0% | 4.8 |
| classic | 8 | 23% (14–35) | 45% | 0% | 32% | 5.3 |
| classic | 9 | 27% (17–39) | 33% | 0% | 40% | 6.5 |
| classic | 10 | 7% (3–16) | 93% | 0% | 0% | 4.7 |
| court | 4 | 83% (72–91) | 17% | 0% | 0% | 3.8 |
| court | 5 | 95% (86–98) | 5% | 0% | 0% | 4.0 |
| court | 6 | 95% (86–98) | 0% | 0% | 5% | 4.2 |
| court | 7 | 13% (7–24) | 87% | 0% | 0% | 4.5 |
| court | 8 | 27% (17–39) | 73% | 0% | 0% | 5.7 |
| court | 9 | 8% (4–18) | 92% | 0% | 0% | 5.0 |
| court | 10 | 5% (2–14) | 45% | 0% | 50% | 5.9 |
| chaos | 4 | 45% (33–58) | 55% | 0% | 0% | 3.2 |
| chaos | 5 | 57% (44–68) | 43% | 0% | 0% | 4.2 |
| chaos | 6 | 43% (32–56) | 18% | 38% | 0% | 4.1 |
| chaos | 7 | 5% (2–14) | 95% | 0% | 0% | 3.8 |
| chaos | 8 | 7% (3–16) | 63% | 28% | 0% | 4.0 |
| chaos | 9 | 12% (6–22) | 62% | 25% | 0% | 4.7 |
| chaos | 10 | 25% (16–37) | 53% | 20% | 0% | 5.2 |
- **cells_flagged:** 12

**مشاهده‌ها:**
- نامتعادل (با ربات‌های ساده): classic 4 نفره: شهر 92% (CI 82–96)
- نامتعادل (با ربات‌های ساده): classic 5 نفره: شهر 90% (CI 80–95)
- نامتعادل (با ربات‌های ساده): classic 10 نفره: شهر 7% (CI 3–16)
- نامتعادل (با ربات‌های ساده): classic 10 نفره: killers 93%
- نامتعادل (با ربات‌های ساده): court 5 نفره: شهر 95% (CI 86–98)
- نامتعادل (با ربات‌های ساده): court 6 نفره: شهر 95% (CI 86–98)
- نامتعادل (با ربات‌های ساده): court 9 نفره: شهر 8% (CI 4–18)
- نامتعادل (با ربات‌های ساده): court 9 نفره: killers 92%
- نامتعادل (با ربات‌های ساده): court 10 نفره: شهر 5% (CI 2–14)
- نامتعادل (با ربات‌های ساده): chaos 7 نفره: شهر 5% (CI 2–14)
- نامتعادل (با ربات‌های ساده): chaos 7 نفره: killers 95%
- نامتعادل (با ربات‌های ساده): chaos 8 نفره: شهر 7% (CI 3–16)

## ✅ Localization & I18n
_رقم فارسی، نشتِ انگلیسی/پایتون، mojibake، برچسب دکمه، نام‌های عجیب، UTF-8_

- **messages_scanned:** 1706
- **latin_digits_in_player_text:** 0
- **english_words:** —
- **python_artifacts:** 0
- **mojibake_messages:** 0
- **messages_starting_ltr:** 0
- **button_labels_over_34_chars:** 0
- **weird_names_joined:** 8/8
- **repo_files_utf8:** بله

## ✅ Playtest & UX
_تله‌متری: خطای هر دکمه، تپ برای هر تصمیم، شلوغیِ گروه، طولِ فازها، آموزش_

- **presses_total:** 2533
- **error_rate_overall:** 3.1%
- **error_heatmap (top):** closevote 74% of 69 | startgame 50% of 24 | scenario 25% of 32 | will 0% of 44 | vote 0% of 270 | sos 0% of 28
- **top_error_messages:** ⛔ فاز اشتباه است. ×17 | ⛔ ⏳ هنوز همه رای نداده‌اند (ممتنع هم رای است)؛ ۴۱۸ ثانیه تا پایان مهلت ×16 | ⛔ این بازیکن‌ها هنوز پیوی ربات را باز نکرده‌اند: آرش، بهار، کاوه، دنیا ×12 | ⛔ ⏳ هنوز همه رای نداده‌اند (ممتنع هم رای است)؛ ۸۴ ثانیه تا پایان مهلت. ×9
- **bot_group_msgs_per_player_day:** 1.73
- **group_chat_msgs_total:** 183
- **taps_per_night_decision:** 1.0
- **game_length_days p50/p90/max:** 5 / 8 / 9
- **nights_needing_grace:** 0
- **games:** 12
- **tutorial_chars:** 805

**مشاهده‌ها:**
- دکمه‌ی «closevote» در 74% از 69 تپ خطا داد — یا جایی نشان داده می‌شود که کار نمی‌کند، یا توضیحش کافی نیست.
- دکمه‌ی «startgame» در 50% از 24 تپ خطا داد — یا جایی نشان داده می‌شود که کار نمی‌کند، یا توضیحش کافی نیست.
- دکمه‌ی «scenario» در 25% از 32 تپ خطا داد — یا جایی نشان داده می‌شود که کار نمی‌کند، یا توضیحش کافی نیست.

### گونه‌هایی که در یک ربات تلگرامی معادل دارند (نه عیناً)
| در بازی‌های ویدئویی | اینجا |
|---|---|
| فریم‌ریت، draw call، GPU | تأخیرِ هر تپ (p50/p95/p99)، زمانِ هر دورِ تایمر برای ۲۰۰ میز، اندازه‌ی اسنپ‌شات |
| NavMesh و مرزهای نقشه | crawl: هر دکمه در ۴۰ وضعیتِ بازی؛ شلوغ‌کار: هر دکمه‌ی کهنه در هر لحظه |
| قطع‌شدنِ دسته/کنترلر | کاربری که ربات را بلاک کرده، پیامِ پاک‌شده، قطعیِ شبکه، RetryAfter |
| Suspend/Resume کنسول | ری‌استارتِ ربات در هر فاز (فقط SQLite می‌ماند) + توقف/ادامه‌ی میزبان |
| مهاجرتِ میزبان (host migration) | ارتقای گروه به سوپرگروه (chat_id عوض می‌شود) + بازی بدون میزبان تا پایان |
| رزولوشن/نسبت تصویر | سقف‌های Bot API: ۴۰۹۶ نویسه، callback ≤ ۶۴ بایت، طولِ برچسب دکمه روی موبایل، راست‌به‌چپ |
| صدا/زیرنویس | ندارد (ربات صدا ندارد؛ کارت نقشِ PNG با فونت فارسی در crawl سنجیده می‌شود) |
| TRC/XR/TCR | ندارد؛ معادلش قواعدِ Bot API بالاست |

