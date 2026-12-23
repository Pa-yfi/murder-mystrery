# Live playtest with six AI players

Six separate AI agents each played one seat at a real-time table, using only what a Telegram user has: the group chat, their own private chat with the bot, and the buttons. They had no access to the source code. They played two full games, one in classic and one in chaos (آشوب), and reported every bug or confusing moment as it happened.

- **Table:** `python -m playtest.live --players "1:آرش,2:Sara,3:مهدی,4:Nima,5:لیلا,6:Ali"`.
  - It runs the real bot and the Telegram simulator, with a real clock and a 1-second tick.
  - Phases are short: night 75 s, discussion 100 s.
- **Player tool:** `playtest/live_cli.py` with the actions `view`, `wait`, `press`, `say`, `type`, `cmd` and `report`.
- **Players:** a mix of Persian and English names. Each had a personality:
  - the host;
  - a talker;
  - a button-curious player;
  - an analyst who checked the clues against the traits;
  - a newcomer who started from the tutorial;
  - a player who plays to win.
- **Raw reports:** `ai_runs/game1_findings.md` (61 reports) and `ai_runs/game2_findings.md` (35 reports).
- **Results:** the town won both games. The server logged no internal errors.

## What they found, and what was done

The scripted harnesses (378–2,520-game sweeps, the chaos monkey and 109,000 crawler taps) passed. They check that the bot works. The AI players found where it **confuses people**, and those are the fixes below. All are in v11.2.

| Theme | Finding (reported by) | Fix |
|---|---|---|
| Group clutter | Errors from a tap ("you can't vote for yourself", "not everyone voted", "slow down") were posted as public messages (all 6) | Button errors are a pop-up only the tapper sees |
| Group clutter | Case file, lab picker, "all buttons" menu and notebook posted into the group on every tap, sometimes with the coin balance (5) | Personal screens tapped in the group go to the player's private chat, with a 📬 pop-up |
| Lost input | Interrogation questions and answers were **cut at 32 characters**: the name sanitizer was applied to free text (2) | Free text is no longer truncated |
| Lost input | A typed answer right after the prompt hit the anti-spam limit and was dropped (3) | Answers to the bot's own prompts skip the rate limit |
| Lost input | Changing a night target quickly replaced the whole menu with "slow down" (1) | The rate limit is a pop-up; night menus are edited in place instead of piling up |
| Flow | The vote stayed open with 6/6 votes in (3) | Votes and juries close themselves when everyone has voted |
| Flow | The role reveal needed a manual 🏁 tap (1); the reveal could be re-posted to the group (2) | It appears by itself when the game ends; a second tap answers privately |
| Flow | Rematch and scenario choice posted a second, frozen lobby card (4) | That message becomes the live lobby card |
| Information | The killer wasn't told the attack failed; the saved player wasn't told they were attacked (2) | Private notes for both |
| Information | Killed and life-imprisoned players got no private message (1) | A private "you're out" message about what's left |
| Information | Lab results never appeared in the morning report (4) | The morning report lists them |
| Information | Temporary jail turned into life imprisonment with no explanation (5) | The verdict, the life line and the status board ("۱ شب تا حبس ابد") explain it |
| Information | "6/6 alive" counted life-imprisoned players (3) | The count is "in the game" |
| Information | A tie with abstentions still arrested someone; no rule was stated (3) | The tally says abstentions aren't counted; the vote card states the plurality and tie-break rule |
| Fair play | Dead and jailed players could still post in the group, and one leaked who she had saved (5) | The bot deletes their messages when it is a group admin and tells them why privately |
| Content | A planted clue matched **no suspect** and was obviously fake (3) | False clues always match an innocent suspect |
| Content | Interrogation tells repeated and contradicted each other ("very calm" next to "hands shaking") (2) | One consistent profile per suspect per night; the instant reaction comes from the same profile |
| Content | The detective's "suspicious" result was read as "neutral" while it was the killer (1) | The role card says killers and neutrals both show as suspicious |
| Content | A morning-titled case had a midnight timeline (1); the case-file footnote named a reporter who wasn't in the game (1) | The timeline matches the case; the footnote is generic |
| Content | The end recap showed only the last 12 log lines, so both murders were missing (5) | The recap shows deaths, arrests, verdicts and lab results; a long story keeps its start and end |
| Buttons | A placeholder "no virtual target" button (typo: مجازی for مجاز) opened the notebook (4) | No placeholder; the panel lists who can't be targeted tonight and why |
| Buttons | "All buttons" showed 20+ actions regardless of state; dead players saw "join" and "end night" (5) | During a game each category shows only what works for that player now |
| Buttons | The admin category was shown to normal players (1) | Admins only |
| Buttons | "Urgent" lab was offered with 0 coins (2); the notebook had no add-note button (1) | Fixed |
| Roles | Detained players were asked "who do you target?" (3); jailed players were promised a defense they couldn't send (2) | Separate panels: the suspect gets defense and answer buttons; jail shows nights left |
| Roles | The interrogator wasn't prompted for the morning verdict (2) | A private verdict prompt each morning |
| Text | The night "time's up" notice repeated itself; "1 people visited"; "next question" before any question (4) | Fixed |

The harness also improved: group messages now show who sent them. The players pointed out they had been guessing.

## Still open (suggestions, not bugs)

- **Endgame pacing:** when every killer is in custody, the last rounds become "abstain and wait" until jail turns to life. Possible answer: end the game early once no killer can act and nothing is left to decide.
- **Tutorial:** a short step-by-step first game (join → ready → night → discuss → vote) instead of a story.
- **Detective claims** are free text and cheap to fake. That's normal in social deduction, but a verifiable "claim" mechanic could be considered.
