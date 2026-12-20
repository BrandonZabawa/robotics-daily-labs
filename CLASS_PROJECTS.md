# Class projects

Spring 2027 at UCF runs Monday January 11 to late April (spring break March 15 to 21). Goal set December 16: finish all three class projects in about 3 months, ideally by the semester's halfway point. Time from `OPERATING_PLAN.md`: one 4-hour window a week per class, so about 32 hours per project by early March and about 60 by late April. Lectures sit outside the window.

## Lineup

| Course | Project | Status |
|---|---|---|
| CAP 6412 | FG AI-Coach Mark 0: the coaching software, plus a robot with camera eyes and button pressers that executes combos with timing | Approved; the professor confirmed the assignments, paper presentation and project can all be solo; 20% of the grade is homework mini quizzes |
| CAP 5610 Machine Learning | Robotics-focused machine learning project. Latest proposal: a mobile Gambit that reads the board and places pieces without breaking chess rules (Elo 500 required, up to 1700). Alternative: a learned grasp network on the SO-ARM101 (brings in point clouds) | Pick one in the first week |
| EEL 6812 Neural Networks and Deep Learning | New: takes the third slot (EEL 5173 Linear Systems Theory in the December 16 plan) | Ideas below. Prerequisite: EEL 5825, EEL 4798, EEL 4750, or consent of the instructor; check the override is on file |
| CAP 5415 Computer Vision (fall 2026) | Gambit vision | Done; final on December 8 |

After spring: the Georgia Tech online master's from fall 2027 if admitted; otherwise the UCF plan continues.

## Rules for all three
- Each class gets its own question and its own deliverables. Reusing one project, or its results, in two classes needs both instructors' permission in writing. Ask before building on shared code too.
- One evaluation harness for every project, built once: fixed seeds, paired comparisons, Wilson intervals and McNemar's test (lab P14), one log format.
- Size each Mark 0 to about 32 hours by early March; anything past that is a stretch goal.
- FG AI-Coach as approved includes hardware. At about 60 hours for the semester, the version that fits is a software Mark 0 with the button-presser robot as the stretch. Decide in the first week.

## EEL 6812 project ideas

Scores from 1 to 5, higher is better. Risk is scored as safety (5 means low risk).

| Idea | Course fit | Reuse | Fits about 60 hours | Robotics portfolio | Risk | Total |
|---|---|---|---|---|---|---|
| C. Arm behavior cloning, DAgger and action chunking in MuJoCo | 4 | 5 | 4 | 5 | 4 | 22 |
| A. Super Mario 64 TAS imitation agent, emulator as a ROS 2 node | 5 | 4 | 3 | 4 | 3 | 19 |
| F. Quantized network on a microcontroller | 4 | 3 | 4 | 4 | 4 | 19 |
| E. Action-conditioned world model of a game | 5 | 3 | 3 | 4 | 3 | 18 |
| D. Teacher-student blind quadruped | 4 | 4 | 2 | 5 | 2 | 17 |
| B. Learned value network to guide TAS input search | 4 | 3 | 3 | 3 | 3 | 16 |

C. Arm behavior cloning, DAgger and action chunking. A simulated arm (SO-ARM101 or UR) learns pick and place from a scripted expert: behavior cloning first, then DAgger, then a transformer with action chunking, compared on the same seeds. The same pipeline as ARES and later Storm work (labs P05, P07, P09, P15, P14). Watch the overlap with CAP 5610 if that project ends up as a grasp network.

A. Super Mario 64 TAS imitation agent. Tool-assisted speedrun input files are expert demonstrations with free labels: replay one in the emulator, record frames and game state per frame, and train a convolutional network or small transformer to predict the inputs. Then measure what any cloned policy suffers from: one early mistake and it drifts off the expert's path. DAgger needs an expert that can answer from any state; a short savestate search can play that role. ROS 2 side: an emulator node publishes `/game/frame` (best-effort quality of service, ROS03) and `/game/state` (a custom message, ROS07), a policy node publishes `/game/input`. Use a ROM dumped from a cartridge you own. Week-1 go/no-go: replay one TAS file twice and reach the same frame-exact state both times; if that fails, switch to a game whose emulator replays deterministically.

F. Quantized network on a microcontroller. A small convolutional network for a robot perception task runs in C++ on a microcontroller, tested against the floating-point model output for output (labs X01, X04). Plays to embedded strengths; feeds Bangboo or ZDog.

E. Action-conditioned world model. Predict the next frames of a game from the current frames and inputs, then plan through the model (lab P13). Same domain as FG AI-Coach, so ask both instructors first.

D. Teacher-student blind quadruped. A PPO teacher with terrain information trains a student that sees only joint history (lab P11). Strong for robotics, but reinforcement learning training time is the risk at 60 hours. This was the pick in the earlier EEL 6812 planning; it scores lower now only on time.

B. Learned value network for TAS search. A network predicts progress from game state and prunes the input search; measured by search nodes needed with and without it. A stretch on top of A.

Recommendation: C if the aim is robotics interviews; A if the aim is a standout project with a video, accepting the emulator risk behind the week-1 go/no-go. Both teach the same core: behavior cloning, DAgger, chunking, paired-seed statistics. Decide by Friday January 15, after reading the syllabus's project rules.

## Milestones at 4 hours a week (C or A)

| Weeks | Hours | Milestone |
|---|---|---|
| 1 to 2 | 8 | Environment and data: simulated arm and scripted expert with 500 demonstrations (C), or emulator node, replay check and dataset (A) |
| 3 to 5 | 12 | Behavior cloning baseline and the evaluation harness on paired seeds |
| 6 to 8 | 12 | DAgger loop; first comparison against the baseline |
| 9 to 11 | 12 | Action chunking with a transformer (C) or the search expert (A); ablations |
| 12 to 15 | 16 | Final runs (100 or more paired seeds per condition), report, video |

To finish by the halfway point, weeks 1 to 8 (32 hours) carry data, behavior cloning and DAgger; chunking becomes the stretch.

Labs that prepare all of this: P05, P07, P09, P14, P15 (see `RESOURCES.md`).
