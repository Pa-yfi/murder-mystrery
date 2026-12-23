# گزارشِ بازیکن‌های هوش مصنوعی

- **Sara** (-, 22:12:21): Bug/UX (end of game 1, #234/#241): city won because Ali got 'حبس ابد' automatically, announced only as a one-line 📣 with no reason/rule (after custody expired? because of new suspect?). Morning card says role not revealed yet end card reveals immediately; مهدی still shown as '🔦 بازجویی' in final status; '۶/۶ زنده' includes the lifer. Replay '🎬 بازسازی پرونده' omits night 1 (the only doctor save, the key moment) and shows unexplained '(فاصله: ۱ شب)' and 'کشته‌ها — هیچ‌کس'.

- **Sara** (-, 22:12:22): Bug (lobby round 2, msgs #244-#246): every join/ready/scenario tap posts a whole new lobby card instead of editing one, so there are 3+ lobby cards with contradictory ready counts (#245 shows 3/6, #246 1/6). Changing scenario silently reset everyone's ready state.

- **آرش** (شب روز 1, 22:13:46): Lobby (game 2): picking a scenario posts a second lobby card (#5 '🎭 سناریوی این میز: آشوب') that never updates (stays at '۴ players, ۲/۴ ready', roles with بقال) while the real card #3 updates; two lobby cards with live buttons.

- **Nima** (شب روز 1, 22:13:49): Game2 case intro #13 (آشوب scenario): clue C3 'ردِ یک آدامس‌جو' (gum chewer) matches NO suspect - habits listed are only سیگاری/قهوه‌خور, nobody chews gum. Clue contradicts the trait table.

- **Nima** (شب روز 1, 22:13:53): Game2 case file #21: C3 shows 'جور با: هیچ‌کسِ زنده' (matches no living person) on night 1 with 6/6 alive - confirms clue belongs to no suspect.

- **مهدی** (شب روز 1, 22:14:00): Game 2 Night 1, case file: clue C3 '🧾 ردِ یک آدامس‌جو کنارِ بساط' matches 'هیچ‌کسِ زنده' - nobody in the suspect list has a gum habit at all (all ☕ are سیگاری/قهوه‌خور), so a dead/useless clue is shown, and the text 'هیچ‌کسِ زنده' implies a dead person has it although all 6 are alive.

- **Nima** (صبح روز 1, 22:14:10): Game2 morning #32: trace line 'دیشب ۱ نفر به Sara سر زدند (قاتل بین آن‌هاست ...)' uses plural verb/pronoun for 1 person; with count 1 it literally says the single visitor is the killer OR doctor - text template needs singular form.

- **Sara** (گفتگو روز 1, 22:14:32): Bug (round 2, day 1): I am dead (💀) yet my group message #40 went through to the living players with no block/warning (I could leak my doctor info / night visit). Also the dead player's DM card #42 says '➡️ بحث کنید، بعد رای‌گیری' although I can neither discuss nor vote; should show spectator/ghost options.

- **Ali** (گفتگو روز 1, 22:14:34): Game 2, day 1 discussion, group #40: a dead player (Sara, 💀) can still post in group and leaks night info ('I saved Mahdi on night 1'). Bot neither deletes nor warns (same for jailed players in game 1, whose card says 'no talking').

- **Ali** (گفتگو روز 1, 22:14:34): Game 2 morning 1 (#32): C4 says attack on مهدی failed, so two attackers exist, but traces say only about Sara; nothing explains to a newcomer that a second killer (serial killer) acts at night in 'آشوب' scenario beyond the role list.

- **لیلا** (گفتگو روز 1, 22:14:41): Game 2 Day1: dead player Sara's group message #40 ('من مُردم ولی...مهدی رو نجات دادم') appears in the group and influences the living; dead players should be muted (message deleted) or told privately.

- **Nima** (گفتگو روز 1, 22:14:46): Game2 discussion #40: dead player Sara can still write in the group and reveal info ('I saved Mehdi on night 1') - bot does not mute/delete messages of dead players or warn them.

- **Sara** (گفتگو روز 1, 22:14:47): Bug (dead player, msgs #48-#49): as the killed doctor, tapping '🌙 اکشن شبانه' replies 'it is not night, do your action next night (night 2) with this button' - I am dead and will never have an action. The '🎮 بازی' category also offers a flat list of 23 buttons (join lobby, end night, close vote, team message...) to a dead player mid-game, with literal *asterisks* in the title.

- **آرش** (گفتگو روز 1, 22:15:04): Game 2 day 1 discussion (#40): a dead player (Sara) can still post in the group and leak info ('من مُردم ولی شب اول مهدی رو نجات دادم'). The bot does not delete/mute messages from the dead.

- **Nima** (صبح روز 2, 22:16:36): Game2 interrogation: immediate reaction #89 says 'خیلی سریع و آماده جواب می‌دهد' (answers very fast) but clue card #98 says 'قبل از هر جواب مکث می‌کند' (pauses before every answer) - direct contradiction. Also first button on #81 is labeled '💬 پرسش بعدی' (next question) before any question was asked.

- **مهدی** (صبح روز 2, 22:16:44): Game 2 night 2: DM all-buttons > 🎮 بازی > '🎮 بازی جدید' while a game is running answers '👥 بازی در گروه انجام می‌شود. ربات را به یک گروه اضافه کن...' - wrong for a player already in a running group game; should say a game is already in progress.

- **آرش** (صبح روز 2, 22:16:48): Game 2 night 2: I was killed (#100 '⚰️ کشته‌شده: آرش') but received NO private message saying I died, that I am out, what I may still do (will/last words, spectate) or that my smuggler win condition is now lost.

- **آرش** (صبح روز 2, 22:16:51): Game 2: after death, pressing '🌙 اکشن شبانه' (#14[0]) replies 'it is not night, do your night action on night 3' - wrong for a dead player; should say you are out. '🎯 توانایی‌های من' correctly says out but uses ⛓️ (prison icon) for death.

- **Nima** (صبح روز 2, 22:17:07): Game2 morning day2: interrogator's verdict window is only the ~30s morning; verdict prompt #99 arrived together with group morning card with about 4s shown on the timer - very easy to miss. Also status shows 'حبس موقت (۲ شب تا حبس ابد)' but verdict #112 never says temporary detention becomes LIFE after 2 nights.

- **لیلا** (اتاق بازجویی روز 3, 22:18:17): Jailed player, night 3: '🌙 اکشن شبانه‌ی من' reply #129 says 'می‌توانی «دفاع من» را بفرستی و به پرسشِ بازجو ... جواب بدهی' but offers no دفاع/جواب button (only داشبورد, منو). The player must dig through همه‌ی دکمه‌ها.

- **لیلا** (اتاق بازجویی روز 3, 22:18:25): Jailed (حبس موقت) player: night reply #129 says she may send «دفاع من», but pressing 🛡️ دفاع من (#130[5]) returns '⛔ فقط متهمِ داخل بازجویی می‌تواند دفاع کند'. Contradictory; for jailed players the text should not promise a defense/answer.

- **Nima** (صبح روز 3, 22:18:41): Game2 interrogation clue card #135 repeats the same bullet twice ('کاملاً آرام است؛ شاید زیادی آرام') and pairs it with 'دستش می‌لرزد' (hands shaking) - duplicated and contradictory clues.

- **Nima** (هیئت منصفه روز 3, 22:19:20): Game2 day3: morning window (~30s) for the interrogator is too short; group morning card #141 and DM verdict prompt #140 were already at ۰:۰۰ when delivered to view, pressing returned '⛔ حکم فقط صبح صادر می‌شود' and control passed to jury #145.

- **Ali** (رای‌گیری روز 3, 22:20:06): Game 2 (after restart) still: DM /start card #157 for a jailed player says '➡️ رای بدهید' though jailed players cannot vote.

- **آرش** (پایان روز 5, 22:24:05): Game 2 end recap (#180 '🎬 بازسازی پرونده'): starts mid-game at day 3 - night 1 (Sara's death), night 2 (my death) and both first votes are missing (looks like a last-N truncation), and 'who killed whom' is never shown. #171 night-timeout message also contains the same '⏳ مهلت شب تمام شد…۱۵ ثانیه' paragraph twice.

- **Nima** (پایان روز 5, 22:24:09): Game2 night5 #171: the 'night deadline passed, 15s extra' notice is posted twice in one message with two different wordings.

- **Nima** (پایان روز 5, 22:24:09): Game2 final screen #180: 'بازسازی پرونده' timeline starts at night 3 - days 1-2 (deaths of Sara and Arash, first detention) are cut off without saying so.

- **Nima** (پایان روز 5, 22:24:09): Game2 status #173: header says '۴/۶ زنده' although two of the four are in life imprisonment (out of the game); counts and ready thresholds are confusing. Life-imprisoned player (#163) can also still chat in the group.

- **لیلا** (پایان روز 5, 22:24:11): Game 2 end recap #180 '🎬 بازسازی پرونده' is truncated: it starts at night 3 and drops nights 1-2, including both murders (Sara night 1, Arash night 2), while listing only 'کشته‌ها — هیچ‌کس' rows and internal lines like 'اکثریت آماده‌ی رای بودند' / 'فرصت اضافه'. Keep deaths, arrests, verdicts; drop system noise.

- **لیلا** (پایان روز 5, 22:24:11): Night 5 #171: the night-timeout notice appears twice in one message ('⏳ مهلت شب تمام شد، ولی هنوز همه تصمیم نگرفته‌اند' followed by a longer copy of the same sentence).

- **Ali** (پایان روز 5, 22:24:12): Game 2 end: #171 shows the night-overtime notice twice in one message (two different wordings). Final status #173 says '۴/۶ زنده' counting both ⛓️ life-sentenced players as alive. Recap 'بازسازی پرونده' is missing days 1-2 (starts at day 3) and says 'هنوز کسی تصمیم نگرفته' (nobody decided) when only some were pending.

- **Sara** (پایان روز 5, 22:24:22): Bug (end of game 2): the whole '🏁 پایان' card is posted twice (#180 and #182).

- **Sara** (پایان روز 5, 22:24:23): Bug (game 2): #171 shows the extra-time notice twice in one message. Replay in #180 is truncated to the last events only: nights 1-2, both murders (Sara, Arash) and Leila's arrest are missing.

- **مهدی** (پایان روز 5, 22:24:30): Game 2 end (#180): detective got 'Ali → مشکوک' but Ali was the KILLER (قاتل‌ها). Role card only says 'خنثی‌ها «مشکوک» دیده می‌شوند', never says what a killer looks like, so players read مشکوک = neutral, not killer (I publicly announced Ali was neutral). Say 'قاتل‌ها و خنثی‌ها هر دو مشکوک دیده می‌شوند' or show a separate verdict for killers.

- **مهدی** (پایان روز 5, 22:24:31): End-of-game '🎬 بازسازی پرونده' (#180) is truncated to the last events only: nights 1-2, both murders (Sara, Arash), all interrogations of days 1-2 are missing; starts abruptly at night-3 lab result. Also pressing '🏁 افشای نقش‌ها' from DM re-posts the entire ending card into the group again (#182), anyone can spam it.
