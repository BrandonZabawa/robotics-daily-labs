# Operating plan: one 4-hour window a day, 7 days a week

Started Sunday December 20, 2026. Labs, Project Storm, interview practice and (from January 11) classes all live inside one 4-hour window a day. This replaces the 9:00 to 5:00 day that used to sit in the Storm deliverables.

## Rules
- One window every day at the same start time. Default 8:00 to 12:30: 4 hours of work plus a 20-minute break and two 10-minute bookends.
- Target: 20 hours of true deep work a week, out of 28 window hours (about 71%).
- Monday to Friday (20 window hours) holds all major work. Saturday and Sunday hold interview practice, resume, applications and the weekly review.
- Required work for the day happens inside the window. Work outside it is optional and does not count.
- Never miss twice: one missed day is allowed, two in a row is not. A holiday runs a 1-hour minimum session.
- Cold attempts follow the README rule (notes closed, no AI, no internet) and `KAIJU.md` (code written by hand).
- Log every block in `tracking/deep_work_log.csv` at shutdown. Run `python tools/scoreboard.py` every Sunday.

## The week

Break season, December 21 to January 8:

| Day | Window | Hours |
|---|---|---|
| Monday | Labs, front-loaded to what Storm needs next | 4 |
| Tuesday | Labs | 4 |
| Wednesday | Project Storm: apply the week's labs | 4 |
| Thursday | Labs | 4 |
| Friday | Project Storm overhaul: Storm leftovers first, evidence table, weekly proof | 4 |
| Saturday | Interview practice 2.5 hours, resume 1.5 hours | 4 |
| Sunday | Interview practice 1.5 hours, applications 1 hour, weekly review and next week's plan 1.5 hours | 4 |

Holiday weeks (December 25 and January 1 are Fridays): Thursday takes the Friday Storm window, Thursday's labs move to the next lab day, and Friday runs the 1-hour minimum (questions from the week's interview bank).

Class season, from Monday January 11 (provisional until the January 17 review):

| Day | Window |
|---|---|
| Monday | EEL 6812 Neural Networks and Deep Learning project |
| Tuesday | CAP 5610 Machine Learning project |
| Wednesday | Project Storm |
| Thursday | CAP 6412 project (FG AI-Coach) |
| Friday | Project Storm overhaul and weekly proof |
| Saturday, Sunday | As in break season, plus class questions in the interview bank |

Lectures sit outside the window. Labs stop in class season, except a lab that a class project or Storm needs that week; it takes part of that window.

Version without Project Storm (added December 21): Wednesday and Friday hold labs instead, in the order near the end of `CLASS_PROJECTS.md`, and all 78 labs finish before the projects do. What each choice does to the coverage of the prep sheet is in the same file. Choose at the January 17 review.

## One window

| Time (default) | Step | Minutes | Deep |
|---|---|---|---|
| 8:00 to 8:10 | Startup: read yesterday's shutdown note; write today's question, prediction and first action | 10 | no |
| 8:10 to 10:10 | Block A | 120 | yes |
| 10:10 to 10:30 | Break away from screens | 20 | no |
| 10:30 to 12:20 | Block B | 110 | yes |
| 12:20 to 12:30 | Shutdown: log both blocks, add 3 to 5 interview questions, write tomorrow's first action | 10 | no |

Most deep minutes possible on a weekday: 230. Weekday target: 192 a day (16 hours a week, 83% of block time). Weekend target: 4 hours of interview practice. Total: 20 hours.

## Calendar, December 20 to January 10

Lab minutes are the notebooks' nominal times; realistic time is 1.4 times nominal (reading plus overrun). What to read for each lab: `RESOURCES.md` or `resources/lab_resources.csv`.

| Date | Window | Nominal minutes | Realistic hours |
|---|---|---|---|
| Sun Dec 20 | Kickoff labs: ROS01, ROS02, ROS04 (the interview bank is empty, so no practice yet) | 175 | 4.1 |
| Mon Dec 21 | Labs: ROS03, ROS09, E01 | 160 | 3.7 |
| Tue Dec 22 | Labs: P01, P02, ROS11 | 180 | 4.2 |
| Wed Dec 23 | Storm window 1: own branch, devcontainer, reproduce the Nav2 issue | | 4 |
| Thu Dec 24 | Storm window 2 (Friday's window, moved) | | 4 |
| Fri Dec 25 | Holiday: 1-hour minimum | | 1 |
| Sat Dec 26 | Interview practice, resume | | 4 |
| Sun Dec 27 | Interview practice, applications, weekly review | | 4 |
| Mon Dec 28 | Labs: ROS05, ROS06, P14 | 180 | 4.2 |
| Tue Dec 29 | Labs: P03, ROS08, ROS12 (about 25 minutes over; the rest rolls to January 4) | 190 | 4.4 |
| Wed Dec 30 | Storm window 3 | | 4 |
| Thu Dec 31 | Storm window 4 (Friday's, moved). Phase 1 checkpoint | | 4 |
| Fri Jan 1 | Holiday: 1-hour minimum | | 1 |
| Sat Jan 2 | Interview practice, resume | | 4 |
| Sun Jan 3 | Interview practice, applications, weekly review | | 4 |
| Mon Jan 4 | Labs: RS06, C01, C02 | 160 | 3.7 |
| Tue Jan 5 | Labs: M02, M03, M04 | 175 | 4.1 |
| Wed Jan 6 | Storm window 5 | | 4 |
| Thu Jan 7 | Labs: P04, P05, E02 | 180 | 4.2 |
| Fri Jan 8 | Storm window 6: overhaul, weekly proof | | 4 |
| Sat Jan 9 | Interview practice, resume | | 4 |
| Sun Jan 10 | Interview practice, applications. Review: set the class-season split | | 4 |

By January 8: 24 labs, including all 16 Storm labs (Phase 1 by December 28, Phase 2 by January 4) and the 5 embedded labs P04 and P05 build on (C01, C02, M02, M03, M04). Left: 27 labs in Cluster A (1,695 nominal minutes, about 40 realistic hours) and 27 in Cluster B (1,585 nominal minutes, about 37 hours). The next 27 run in the order at the end of `RESOURCES.md` (P06 and the rest of the learning track first).

## Does 20 hours Monday to Friday hold everything?

| Season | Work | Hours needed per week | Verdict |
|---|---|---|---|
| Break, December 21 to January 8 | Storm 8 hours plus 3 lab windows | 20 | Fits: 3 labs a window runs 3.7 to 4.4 realistic hours |
| Break, against the old dates | Storm Mark 0 by January 18; all 46 Cluster A labs by January 8 | 60 to 75 Storm hours in total; about 66 lab hours | Does not fit: about 24 labs by January 8, Mark 0 between February 10 and 24 |
| Classes, from January 11 | Storm 8 hours plus 3 project classes | 8 plus about 18 (common guideline: 2 hours of outside work per credit hour, 9 credits) | Fits only at 4 hours a week per class (two thirds of the guideline) with labs stopped |

At 12 class hours a week, each project gets about 32 hours by the semester's halfway point (8 weeks, around March 5) and about 60 hours by late April. Scope each Mark 0 to that. If the first two weeks of class show it does not fit, the levers in order: cut a Mark 0's scope; after Phase 1, drop Storm to 4 hours a week (Phase 2 then ends between mid-March and early April); use the Sunday planning time. Adding window hours is last, because it breaks the 4-hour design.

## Project Storm at 8 hours a week
- Windows: Wednesday and Friday (Wednesday and Thursday in the two holiday weeks), 4 hours each, from December 23.
- Estimates: Phase 1 is 27 to 33 hours, Phase 2 is 33 to 42 hours, 60 to 75 in total (DAgger excluded).
- With no missed windows, Phase 1 lands between window 7 (Wednesday January 13) and window 9 (Wednesday January 20); both phases between window 15 (Wednesday February 10) and window 19 (Wednesday February 24).
- January 18, the date in the CAP09 README, cannot be reached at 8 hours a week. The proof that work is moving: the evidence table and one status line every Friday.
- Details and checklists: `capstones/CAP09_project_storm_contributions/DELIVERABLES.md`.

## Interview prep from the week's work

Weekdays, in the 10-minute shutdown:
- Each lab adds 3 to 5 questions to `tracking/interview_bank.csv`: a concept ("why") question, a math question, a code or design question, and a "what breaks" question. Example after P02: why does inflating obstacles by the robot radius let A* treat a disc robot as a point?
- Each Storm window adds 1 technical question and one line to a STAR story (situation, task, action, result with a number).
- Class season: 2 questions per class session.
- Volume at break pace: about 9 labs a week times 4 is 36 questions, plus 2 from Storm.

Saturday, 2.5 hours (deep):
- Answer the week's new questions out loud on a timer: 2 minutes for a concept question, 5 minutes for math or code on paper.
- Score each 0 to 3 against your own notes (0 blank, 1 partly right, 2 right with gaps, 3 interview-ready). Log every attempt in `tracking/interview_log.csv`.

Sunday, 1.5 hours (deep):
- Retest every question scored 0 or 1 on Saturday.
- Spaced review: older questions due 1, 3, 7 and 21 days after their last pass.
- One 30-minute mixed mock interview: no notes, recorded, scored afterwards.

Consistency, the objective number for the skill tracker: a question is consistent when its last 3 attempts, on 3 different days, all scored 2 or 3. Weekly number: consistent questions divided by questions in the bank. The scoreboard prints it.

Resume (Saturday, 1.5 hours) and applications (Sunday, 1 hour, one batch) are shallow work: they sit in the window and do not count toward the 20 deep hours.

## Deep work metric

True deep minutes: single-task work on the block's planned output at full effort, such as writing code or tests by hand, a derivation, reading a source with notes, or running an experiment you wrote a prediction for. Not counted: installs and setup that need no thought, waiting on a build or simulation without working the problem, messages, email, planning past the 10-minute startup.

One row per block in `tracking/deep_work_log.csv`:

| Column | Meaning |
|---|---|
| date | YYYY-MM-DD |
| block | A, B, or W (weekend) |
| planned_start, actual_start | HH:MM; the start delay is the difference |
| block_minutes | length of the block |
| deep_minutes | true deep minutes inside it; be strict |
| interruptions | times you switched to anything else |
| focus | 1 to 10 |
| work | labs, storm, class, interview, resume, applications, review |
| output | what exists now that did not before, such as "P02 scored 9 of 10" or "3 runs logged, 1 cause ruled out" |

Weekly scoreboard (`python tools/scoreboard.py`):

| Measure | Target |
|---|---|
| True deep hours for the week | 20 or more |
| Weekday deep hours | 16 or more |
| Days with a logged session | 7 of 7; never two empty days in a row |
| Median start delay | 10 minutes or less |
| Longest block with no interruption | grows month over month |
| Interruptions per deep hour | falls month over month |
| On-time deliverables (`tracking/deliverables.csv`) | 90% or more |
| Interview consistency | rises week over week |

Peak window: the scoreboard averages focus by start hour over the last 28 days. When another start hour averages at least 1 point higher for 2 weeks, move the window there.

Pushing further, decided at the Sunday review:
- Level up after 2 weeks in a row at 20 or more deep hours and 90% or more on time. Raise one lever by one step: Block A plus 10 minutes (cap 150), interruption target minus 1, nominal lab minutes per window plus 10, or the next Kaiju level (`KAIJU.md`).
- Deload after 2 weeks in a row under 20 hours: add no hours. Cut the lowest-value item and fix the biggest leak in the log (start delay, interruptions, or outputs too vague to check).
- More than 4 hours a day does not raise the score. The 4-hour ceiling is the design.

Why 7 days: a small daily gain compounds.

$$1.01^{365} \approx 37.78 \qquad\qquad 0.99^{365} \approx 0.026$$

Treat this as a direction, not a measurement. The weekly scoreboard trend is the measurement.

## Sunday review (inside Sunday's window)
1. `python tools/scoreboard.py`: read the week's numbers.
2. `tracking/deliverables.csv`: fill in done dates; add next week's deliverables with due dates.
3. Storm: evidence table current; next Wednesday's first question written.
4. Next week's labs: the calendar above, then the order in `RESOURCES.md`.
5. Apply the level-up or deload rule and write one line on what changes.

## Files
- `tracking/deep_work_log.csv`, `tracking/interview_bank.csv`, `tracking/interview_log.csv`, `tracking/deliverables.csv`
- `tools/scoreboard.py`: the weekly numbers. `python tools/scoreboard.py --week 2026-12-21` shows a past week (any date in it).
