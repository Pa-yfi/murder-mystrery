# گزارشِ بازیکن‌های هوش مصنوعی

- **آرش** (شب روز 1, 22:03:06): Night 1, DM #25 (Scapegoat, no night action): the button '— امشب هدفِ مجازی نداری —' ('you have no valid target tonight') answers with an unrelated 'findings/notes' panel (یافته‌های نقش تو / یادداشت‌ها). Expected: nothing / a short toast, or no button at all.

- **آرش** (شب روز 1, 22:03:06): Night 1: '🎯 توانایی‌های من' (#18[0]) lists for the host '👑 میزبانی: توقف/ادامه، انتقال میزبانی، شروع بازی' although the game is already running; 'شروع بازی' should not be listed.

- **لیلا** (شب روز 1, 22:03:06): Night 1, DM #26 (role: interrogator, no night action): button [0] reads '— امشب هدفِ مجازی نداری —'. 'هدفِ مجازی' means 'virtual target' in Persian; intended 'هدفِ مجاز نداری'. Also a role without any night action should not show a placeholder button at all.

- **Nima** (شب روز 1, 22:03:08): Game1 night1, DM #33: a villager (no night role) opening 'my night action' gets a button '— امشب هدفِ مجازی نداری —' (no legal target tonight), which reads like a targeting error; a no-op placeholder button should not be shown.

- **Nima** (شب روز 1, 22:03:08): Game1 case intro #17: title 'مرگ صبح جمعه' (Friday MORNING death) + twist 'morning tea was drunk by someone else' contradicts timeline: victim last seen 22:30, noise 23:15, body found 00:05 at night. Story and timeline do not fit.

- **Ali** (شب روز 1, 22:03:08): Night 1, DM #35 (kill confirmation): 'ثبت شد' is printed twice ('✅ ثبت شد — هدف: آرش' then 'ثبت شد' again). Minor duplicate text.

- **Nima** (شب روز 1, 22:03:08): Game1 case file #34 footnote says 'گزارش خبرنگار ممکن است درباره‌ی پزشک باشد' (a reporter/journalist report) but no reporter role exists in this scenario's role list; confusing example.

- **Nima** (شب روز 1, 22:03:08): Game1 pressing 🗂️ پرونده on the group card (#17/#24) posts a full long case file into the GROUP (#34) for each player who taps it - floods the chat and pushes live phase cards away; should be private/popup.

- **Nima** (صبح روز 1, 22:03:11): Game1 night1 DM #33 button [0] '— امشب هدفِ مجازی نداری —' answers with the notebook screen ('یافته‌های نقش تو / یادداشت‌های خودت') -> unrelated response.

- **Ali** (گفتگو روز 1, 22:03:16): Morning day 1, DM #43 to killer: attack on آرش failed but killer is never told directly 'your target was protected'; only a cryptic 'you met Sara next to آرش'. A newcomer doesn't know whether the kill worked or why. Group #42 says 'کشته‌شده: هیچ‌کس' and only mentions the failed attack in parentheses inside a coffee clue.

- **مهدی** (گفتگو روز 1, 22:03:17): Night 1, DM #29 (detective target menu): pressing [3] Nima then immediately [1] Ali (changing target) returned '⏳ کمی آرام‌تر' and the whole menu message #29 was REPLACED by that text - all target buttons gone. Expected: a popup/toast only, menu kept. The bot itself says 'you can change target until morning', but changing quickly destroys the menu.

- **Nima** (گفتگو روز 1, 22:03:18): Game1 discussion #50: ready counter shows '✋ ۰/۴ آماده‌ی رای' while 6 players are alive; it is the majority threshold but reads as 'only 4 players'. Label should say e.g. '۰ از ۶ (۴ لازم)'.

- **آرش** (گفتگو روز 1, 22:03:24): Morning 1 (#42): news says 'کشته‌شده: هیچ‌کس' and the only explanation is buried inside clue C4 ('ردِ حمله‌ی ناکام به آرش'). No clear line like 'someone was attacked but survived', and the attacked player gets no private message about it. It also publicly reveals that I was attacked inside a clue line, mixed with clue text.

- **Nima** (گفتگو روز 1, 22:03:24): Game1 discussion #52/#55/#56: lab 'normal or urgent?' prompts are posted as public group messages showing the clicker's coin balance ('موجودی: ۰ 🪙'), with group-visible buttons anyone can tap; urgent button offered even with 0 coins. Should be a private popup.

- **Sara** (گفتگو روز 1, 22:03:25): UX (day 1 discussion, msgs #49/#52/#55/#56): every player who taps 🧪 Lab posts a new lab menu / urgency prompt into the GROUP chat; these pile up and clutter discussion, and reveal who is using the lab. Expected: popup or DM.

- **لیلا** (گفتگو روز 1, 22:03:31): Day 1 DM menu #51 (shown after submitting will) offers a '🛠️ ادمین' button to a normal player (uid 5). Tapping it opens the admin submenu #61 (panel, active games, users, stats, ban); each item then says '⛔ دسترسی ادمین لازم است'. Non-admins should never see the admin button/menu.

- **لیلا** (گفتگو روز 1, 22:03:31): Day 1 group: personal menus/pickers opened by players (lab picker #49, '🧪 سرنخ C4 عادی یا فوری' #52/#55/#58, '⛔ آزمایشگاه امروز یک نمونه گرفته' #64, all-buttons #31/#37, case file #34) are posted as new messages in the group chat and drown the real discussion. These should be popups/DM. Also lab 'فوری ۳۰ سکه' offered when balance is 0.

- **Nima** (رای‌گیری روز 1, 22:04:02): Game1 vote #81: error replies to button taps (#85 '⛔ نمی‌توانی به خودت رای بدهی', #87 '⛔ هنوز همه رای نداده‌اند...', earlier #64 lab limit) are posted as new public GROUP messages instead of a private popup alert; clutters the chat and exposes who tried what.

- **لیلا** (رای‌گیری روز 1, 22:04:06): Day 1 vote phase: error replies for one player's tap are posted publicly in the group, e.g. #85 '⛔ نمی‌توانی به خودت رای بدهی' and #87 '⛔ هنوز همه رای نداده‌اند... دوباره بزن' (each with a lonely 🏠 منو button). They should be private popups (answerCallbackQuery).

- **مهدی** (رای‌گیری روز 1, 22:04:07): Day1 discussion/vote: per-user errors/confirmations are posted as public GROUP messages (#64 '⛔ آزمایشگاه امروز یک نمونه گرفته', #85 '⛔ نمی‌توانی به خودت رای بدهی', #87 '⛔ هنوز همه رای نداده‌اند...') with a 🏠 menu button. Also lab prompt (#52,#55,#58), believe-picker (#77) and whole case file (#34,#70) posted to group every time any player taps a button on the group card. Group chat becomes a wall of duplicate menus. Expected: popup alert / private message.

- **Sara** (رای‌گیری روز 1, 22:04:20): UX (day 1 vote): error popups like ⛔ 'you cannot vote yourself' (#85) and ⛔ 'not everyone voted yet, wait 44s' (#87), and lab '⛔ one sample per day' (#64) are posted as GROUP messages visible to everyone instead of private popups; this spams the group and leaks who tried what.

- **آرش** (رای‌گیری روز 1, 22:04:32): Vote day 1: error toasts are posted as permanent GROUP messages instead of a private popup: #85 '⛔ نمی‌توانی به خودت رای بدهی' (my self-vote) and #87 '⛔ هنوز همه رای نداده‌اند…' (someone pressing 📊 بستن رای‌گیری), each with a 🏠 menu button. They clutter the chat and reveal who tried what.

- **آرش** (رای‌گیری روز 1, 22:04:32): Vote day 1 (#81): card shows '۶/۶ رای ثبت شده' with 24s left but the vote does not close automatically even though everyone has voted (players have to press 📊 بستن رای‌گیری or wait).

- **Sara** (اتاق بازجویی روز 2, 22:04:50): UX (night 2 doctor protect, msg #98): target list silently omits آرش (protected last night) and Ali (in custody) with no explanation; add a line like 'آرش را دو شب پشت‌سرهم نمی‌توانی؛ Ali در بازداشت است'. Also self-protect is once per game but the prompt doesn't warn it will consume it.

- **Nima** (اتاق بازجویی روز 2, 22:04:51): Game1 vote: after all 6/6 votes were recorded (#81) the vote stayed open until the countdown expired; should auto-close when everyone has voted. Also result header counts 'ممتنع ۱' although no abstain was tapped by most - no per-voter list shown (who voted whom is not visible).

- **Sara** (اتاق بازجویی روز 2, 22:04:52): Polish (night action confirmation msg #99): 'ثبت شد' appears twice (✅ ثبت شد — هدف: Sara / ثبت شد).

- **Ali** (اتاق بازجویی روز 2, 22:05:00): Night 2 while held for interrogation (killer), DM #101: header asks 'who do you target tonight?' but there is only a button '— امشب هدفِ مجازی نداری —'. No explanation that being detained blocks your action. Group #96 even says 'متهم در بازداشت ... بقیه اکشن دارند' but still shows 'اکشن شبانه‌ی من' to the suspect.

- **مهدی** (اتاق بازجویی روز 2, 22:05:12): Night 2 detective: each tap on the target menu (#100) spawns a NEW confirmation menu (#102 '✅ Sara', then #108 '✅ لیلا') while the old #100 and #102 stay with live buttons; several contradicting menus pile up in DM. Expected: edit the same menu in place.

- **آرش** (اتاق بازجویی روز 2, 22:05:18): Night 2 '🎛️ همه‌ی دکمه‌ها' → '🔦 بازجویی و دادگاه' (#106): every role sees every button. Non-interrogator opening '⚖️ حکم بازجو' gets the full verdict panel (#113 '🔒 حبس موقت برای Ali / 🔓 تایید بی‌گناهی') and only on tap is refused. '🕊️ آزادی زندانی قبلی' shows '— کسی در دسترس نیست —' whose tap returns the generic all-buttons menu (unrelated). '📊 نتیجه‌ی هیئت' says 'not all jury members voted, 50s left' although no jury exists (#116 says jury only after an interrogation night). Refusals are posted as permanent group messages (#111-#117), very spammy.

- **Ali** (اتاق بازجویی روز 2, 22:05:19): Day/night 2, group #112-#121: every mis-press by any player posts a public error card ('⛔ ...' + 🏠 منو button) into the GROUP (e.g. #112, #115, #116, #117, #119, #121). Should be a private popup; floods the group and hides game messages.

- **لیلا** (صبح روز 2, 22:05:47): Night 2 interrogation: many players' taps on '🔦 بازجویی و دادگاه' submenu produce public group messages (#112 '⛔ پرسشی بی‌جواب برای تو نیست', #113 rate limit, #114 '🕊️ کدام زندانی را تبرئه می‌کنی' with '— کسی در دسترس نیست —', #115/#116/#117/#119/#121). Group becomes flooded with error messages; all should be private popups. Also the submenu #106 shows actions (حکم بازجو, دفاع من, جواب به بازجو) to every player regardless of role/phase.

- **لیلا** (صبح روز 2, 22:06:11): Night2->Morning2: morning card (#127) gives the interrogator only ~10-30 s to press the verdict while the card says 'بازجو درباره‌ی Ali حکم بدهد' but interrogator gets no private DM prompt/reminder in the morning; verdict buttons 🔒/🔓/⚖️ are shown to everyone in the group. Also line 'همه‌ی نقش‌ها تصمیمشان را گرفتند؛ شب زودتر تمام شد' shown although accused never answered the interrogator question and no one notified him prominently.

- **Sara** (صبح روز 2, 22:06:18): Bug/UX (night 2, msgs #113-#126): all '⛔ not allowed' replies (only the suspect can defend, only interrogator gives verdict, jury not possible yet, rate-limit '⏳ کمی آرام‌تر', and #114 'which prisoner to acquit' with a dummy button '— کسی در دسترس نیست —') are posted into the group chat for everyone. They should be private popups. Also the group shows a '🔦 دادگاه' category to people who cannot use it.

- **لیلا** (گفتگو روز 2, 22:06:27): Day 2 discussion #134: ready counter shows '✋ ۰/۳ آماده‌ی رای' while 6 are alive (1 jailed, 5 can talk); looks like only 3 players. Label should say e.g. '۰ از ۵ (۳ لازم)'.

- **Nima** (گفتگو روز 2, 22:06:32): Game1 day2 menu #137 '🎮 بازی' (from #136 همه‌ی دکمه‌ها) lists 22 buttons regardless of phase/role: new game, blitz, lobby join/leave, ready, start, night action, end night, team message, 'end and reveal' - all shown to a plain villager mid-day. Should show only currently valid actions; rate-limit '⏳ کمی آرام‌تر' reply #136 is also posted publicly in the group.

- **Ali** (گفتگو روز 2, 22:06:33): Day 2 interrogation, DM #110: the interrogator question arrived cut off mid-sentence: «علی، دیشب دقیقاً کجا بودی و قهوه» (ends at 'و قهوه'). Also the question shows no deadline, and the group morning card gives no reminder that a question is pending for the suspect.

- **Nima** (گفتگو روز 2, 22:06:38): Game1 notebook #146/#148: shows 'یادداشت‌های خودت: خالی' but offers no button to add a note (only 🏠 منو) - player cannot find how to write one.

- **Nima** (گفتگو روز 2, 22:06:45): Game1 discussion #134: '🗳️ شروع رای‌گیری' button shown to everyone but only the host may use it (non-host gets public '⛔ فقط میزبان...' reply in group).

- **Ali** (گفتگو روز 2, 22:06:59): Jailed player: DM /start card (#151) tells me '➡️ بحث کنید، بعد 🗳️ رای‌گیری' while my status is 🔒 حبس موقت, and 'توانایی‌های من' says jailed = 'نه اکشن، نه رای، نه حرف' but my group messages (e.g. #150) are accepted with no warning/removal. Instructions contradict.

- **Sara** (اتاق بازجویی روز 3, 22:08:06): Bug (night 3, I am doctor AND the suspect in interrogation, msg #187): tapping '🌙 اکشن شبانه‌ی من' shows 'امشب از چه کسی محافظت می‌کنی؟' with only a dummy button '— امشب هدفِ مجازی نداری —'. It should say 'you are in custody, no night action tonight' and not show the night action button.

- **لیلا** (اتاق بازجویی روز 3, 22:08:19): Night 3 interrogation #188/#189: flood limiter rejects the interrogator's typed question ('⏳ کمی آرام‌تر') when sent right after pressing '💬 پرسش بعدی'. The rejected text is lost; answering a bot prompt should be exempt from rate limiting.

- **لیلا** (اتاق بازجویی روز 3, 22:08:38): Night 3 interrogation: after the rate-limited message (#189) the pending-question state is silently lost: retyping the question in DM just returns the generic dashboard #190 and the question is never delivered to the accused; no warning. Also dashboard says '🌙 امشب اکشنی نداری' to the interrogator during interrogation night, when questioning IS their action.

- **Sara** (صبح روز 3, 22:08:57): Bug (night 3 interrogation answer, msgs #195-197): right after tapping 🗣️ answer, sending the text got '⏳ کمی آرام‌تر' and the answer was dropped. Rate limit should not eat a requested text reply with ~14s left on the clock (and message should say the reply was NOT saved).

- **Sara** (صبح روز 3, 22:09:02): Bug/UX (morning 3, msg #199/#201): the text I typed as interrogation answer after the rate-limit was silently turned into a 'current game' card (answer lost, no notice to me or the interrogator). Also #199 status shows '❌۱' clue disproven but the morning card never says which clue the lab disproved. Verdict buttons 🔒/🔓 are shown in the group to everyone though only the interrogator can use them.

- **لیلا** (صبح روز 3, 22:09:22): Day 3 morning #199: the lab result promised earlier (#56 'نتیجه ۲ شب دیگر برای همه اعلام می‌شود') is never announced; the morning card only says '🔎 امشب سرنخ تازه‌ای پیدا نشد' and the clue counter silently changes to ❌۱ (C1 fake). Players must open the case file to notice.

- **مهدی** (گفتگو روز 3, 22:09:27): Day 3 morning (#199): lab result for C1 was never announced publicly (lab message #56 promised 'نتیجه ۲ شب دیگر برای همه اعلام می‌شود'). Morning card says '🔎 امشب سرنخ تازه‌ای پیدا نشد' with no lab result; C1 just silently shows ❌ in status counts/case file. Expected a lab-result line in the morning.

- **Sara** (گفتگو روز 3, 22:09:35): Confusion (day 3): when the presumed killer is in temporary custody (حبس موقت, 2 nights), nothing tells players how the game can end — whether custody counts as removal, when it expires, or that voting a new suspect is needed. Morning card #199 and the verdict #131 should state what happens after 2 nights.

- **آرش** (گفتگو روز 3, 22:09:41): Morning 3 (#199): lab result for clue C1 (sent on day 1, due 2 nights later) is never announced in the group or morning card (card says '🔎 امشب سرنخ تازه‌ای پیدا نشد'); only the counter changes to ❌۱ and the case file shows C1 as ❌. Earlier message #56 promised 'نتیجه ۲ شب دیگر برای همه اعلام می‌شود'.

- **Nima** (رای‌گیری روز 3, 22:10:19): Game1 day3: killing has stopped since Ali was put in temporary jail (nights 2-3) but the game does not end and there is no visible way to resolve it; detention lasts '۲ شب' per verdict #131 but message never says what happens after; players are confused ('if Ali is the killer why does the game not end?').

- **لیلا** (اتاق بازجویی روز 4, 22:11:13): Day 3 vote result #221: tally 'مهدی ۲ · ممتنع ۲' (tie) still sends مهدی to interrogation, although the vote card says abstain counts as a vote. A tie should mean nobody is sent, or explain the tie-break.

- **مهدی** (اتاق بازجویی روز 4, 22:11:13): Day 3 vote (#214 -> #221): result 'مهدی ۲ · ممتنع ۲' was a TIE between a player and abstain, yet مهدی was sent to interrogation. Card says abstain counts as a vote, so a tie with abstain should not arrest anyone. Also 2 votes of 5 eligible can jail a player.

- **Sara** (اتاق بازجویی روز 4, 22:11:18): Confusion (vote day 3, msg #221): 'مهدی ۲ · ممتنع ۲' tie still sends مهدی to interrogation; no tie rule is stated anywhere. Also the calendar strip on #221 dropped 🌙۱ (only shows last 6 phases), which looks like data disappeared.

- **مهدی** (اتاق بازجویی روز 4, 22:11:33): Night 4 (#227-#230): rate limiter rejects the free-text ANSWER typed a second after pressing '🗣️ جواب بده' ('⏳ کمی آرام‌تر') - a user's composed message is dropped. Also interrogator question in #227 appears cut off ('دقیقاً بگ'). Also detective while held sees '— امشب هدفِ مجازی نداری —' with no explanation that being interrogated blocks the night action (#221 card shows the 'night action' button to the accused).

- **مهدی** (پایان روز 4, 22:11:56): Night 4: the lost answer above is confirmed - after the rate-limit reply the pending 'write your answer' state was dropped, so the next typed text was treated as a normal DM and the bot showed the '🎮 بازیِ جاری' dashboard (#231). Only re-pressing '🗣️ جواب بده' worked.

- **آرش** (پایان روز 4, 22:12:00): Game 1 end (#234/#241): Ali's jump from temporary custody to life imprisonment ('⛓️ Ali حبس ابد گرفت') happens with no explanation (why/when temporary custody converts), and the game ends the same message. The '🎬 بازسازی پرونده' recap omits night 1 (the failed attack on آرش) and day-1 vote tally, and lists '✋ اکثریت آماده‌ی رای' lines that are not useful.

- **آرش** (لابی روز 0, 22:12:06): Rematch (🔁 on #241): posts two identical new lobby cards (#244 with '🔁 دور جدید با همان ترکیب' header and #245 again), duplicated in the group.

- **لیلا** (لابی روز 0, 22:12:08): Game end: two identical 'دور جدید' lobby messages posted (#244 and #245) after '🔁 همین ترکیب' (probably two taps, not deduplicated).

- **لیلا** (لابی روز 0, 22:12:08): Game end: the accused's answer #243 (interrogator DM) arrives after '🏁 پایان' and still offers '🔒 حبس موقت / 🔓 آزادی' buttons for a finished game. Also it arrived only after interrogator pressed 'بازجویی تمام شد', so the interrogator never saw the answer in time.

- **لیلا** (لابی روز 0, 22:12:08): Game 1: Ali's temporary jail (verdict #131 'حبس موقت ۲ شب، آزادی فقط با تایید بی‌گناهی') silently turned into '⛓️ حبس ابد' (#234) and ended the game; nothing ever told players that an expired temporary jail becomes life. Also status shows '۶/۶ زنده' with a lifer counted as alive.

- **Ali** (لابی روز 0, 22:12:11): Game 1 end: rematch lobby posted twice back-to-back (#244 and #245, identical lobby cards, first one titled 'دور جدید با همان ترکیب').

- **Ali** (لابی روز 0, 22:12:11): Morning day 4 (#234): status header says '۶/۶ زنده' although Ali is ⛓️ حبس ابد (removed from game). Also 'روز ۴ · پایان' says press 🏁 to end, game is over but needs a manual tap before the reveal appears — a newcomer expects automatic reveal.
