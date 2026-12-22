# Robotics daily labs

Nickname: the Kaiju Robotics Prep Repo. Insanely challenging, rewarding, and built so the only way through is to adapt.

| Start here | What it holds |
|---|---|
| [OPERATING_PLAN.md](OPERATING_PLAN.md) | One 4-hour window a day, 7 days a week: the week, the calendar to January 10, interview prep, the deep work metric |
| [KAIJU.md](KAIJU.md) | Code written by hand; 17,658 pass or fail conditions with live progress and a log |
| [RESOURCES.md](RESOURCES.md), [resources/lab_resources.csv](resources/lab_resources.csv) | What to read for each lab, as a page and as a spreadsheet |
| [DELIVERABLES.md](capstones/CAP09_project_storm_contributions/DELIVERABLES.md) | Project Storm at 8 hours a week |
| [OPEN_SOURCE.md](OPEN_SOURCE.md) | RoboCloud Hub open-source projects to study, test and extend |
| [CLASS_PROJECTS.md](CLASS_PROJECTS.md) | The 3 spring projects (FG AI-Coach, Super Mario 64 agent, Mobile Gambit): objectives, skills week by week, coverage of the prep sheet |
| [VISION.md](VISION.md) | Skill tracker, content, channel and company notes for later |

78 small daily labs. The first 60 cover the robotics-relevant concepts of the Skill Hub of the robotics prep sheet (167 of its 232 concepts; the rest were cut on purpose, see PLAN.md) plus a ROS 2 track; 16 more fill AI and middle-layer gaps (point clouds, scan matching, neural networks, diffusion, evaluation statistics and others), and 2 motion control labs (M05, M06) were restored on Dec 14. Each lab is a Google Colab notebook:

| Part | What it is |
|---|---|
| Map | the concept as tables, diagrams and LaTeX math |
| Tasks | stubs you fill in, each followed by `lab.check(...)`, an automatic grader |
| Math checkpoint | numeric answers, `lab.answer(...)` |
| Concept checkpoint | one multiple choice, one written explanation scored against a rubric |
| Score | `lab.score()` prints one line: code, math, concept, hints, minutes, score out of 10 |

Bloom levels 1 to 5 are tagged on every checkpoint question.

## Daily routine

1. Open today's lab from [SCHEDULE.md](SCHEDULE.md) (Colab badge at the top of each notebook).
2. **File → Save a copy in Drive** (or GitHub) so your work survives the session.
3. Run the setup cell. It clones this repository into the Colab machine and loads the graders.
4. Cold attempt: notes closed, no AI, no internet. Fill every `TODO`, run the check under it.
5. Do both checkpoints, then `lab.score()`.

Scoring: code 4 points (checks passed / checks in the lab), math 3, concept 3 (choice right plus the rubric points you
honestly hit). `lab.hint("name")` is allowed but logged, because a hinted attempt is not a cold attempt.

## Languages

This repository is **C++17 or Python 3 only**. Plain C is for the non-robotics C repository and is refused by the graders.

| Layer | Language | How the grader takes it |
|---|---|---|
| Bare metal (C01 to C08) | C++ | compiled with sanitizers, or built with `arm-none-eabi-g++` and run on an emulated Cortex-M3 (QEMU) |
| Drivers, protocols, control, real-time, reliability, hardware | Python **or** C++ | the C++ cell after each task includes `roboprep/c/include/<lab>.h`; `lab.check("name", "file.cpp")` compiles it into a shared library and runs the **same tests** |
| ROS 2 nodes | Python (rclpy) **or** C++ (rclcpp) | `lab.check("name", "node.cpp")` builds a colcon package around your file and runs the same checker against it |
| Vision, estimation, planning, learning, compute | Python | |

A check counts as passed if either language passes. C++ details:

- `g++ -std=gnu++17 -Wall -Wextra`; warnings are shown. A `.c` file is refused with a message telling you to rename it.
- Your file implements the header's functions (they have C linkage through `extern "C"`) and can use classes and the standard library inside.
- Startup code and interrupt handlers on the Arm board are wrapped in `extern "C"` so the linker script finds the plain names.
- Tests run in a forked process: a segfault or an infinite loop is reported as a failed check, not a dead notebook.

Python only, by nature: the BitBake evaluator and sstate tasks (R05, R06: BitBake itself is Python), the traceability
parser (RS02), quizzes, launch, URDF, YAML and device tree files, the QoS rules function (ROS03), and the behavior
tree composition (RS07 Task 2; the node classes in Task 1 have a C++ path).

First ROS lab of a Colab session: ROS 2 Jazzy installs through RoboStack in 3 to 5 minutes. The first C++ ROS check
adds compilers and takes 1 to 2 minutes per node build.

## Adding harder levels

Every notebook ends with a **Level 2 and beyond** section that says exactly where things go:

1. A markdown cell and a stub cell in the notebook, above the score cell.
2. A grader `check_L2_<name>` in `roboprep/checks/<lab>.py` (plus `c_L2_<name>(lib)` for a C++ path).
3. `lab.check("L2_<name>", ...)` under the stub. Every `check_` function counts toward the code score.
4. Commit to your branch and set `BRANCH` in the setup cell so Colab clones it.


## Solutions

The answer keys live in a separate private repository, `robotics-daily-labs-solutions`, so this one stays a clean slate
for you and for anyone who branches from it. To verify the graders against them, clone both side by side and run:

```bash
python tools/run_all.py --keys ../robotics-daily-labs-solutions/answer_key
```

The graders in `roboprep/checks/` hold expected values; do not open them before you score.

## Layout

```
labs/<track>/<ID>_<title>.ipynb   the labs (the source of truth: edit these directly)
roboprep/core.py                  Lab: checks, answers, rubric, score
roboprep/cbind.py                 C++ grading: compile, wrap with ctypes, run isolated
roboprep/ros.py                   ROS 2 environment, background nodes, colcon builds for C++ nodes
roboprep/checks/<lab>.py          one grader per lab
sprint/ embedded/ capstones/ drills/   the 26-week plan, see PLAN.md
roboprep/c/include/<lab>.h        C++ declarations for each lab
curriculum/concepts.csv           the 232 Skill Hub concepts (167 covered by the labs) plus the gap-fill concepts
curriculum/labs.csv               lab list for importing into the sheet
curriculum/project_skills.csv     which class project uses which skill, in which weeks
SCHEDULE.md, CURRICULUM.md        generated by tools/index.py from the notebooks' metadata
RESOURCES.md                      what to read per lab: RoboCloud Hub lessons, docs, book chapters, papers
resources/lab_resources.csv       the same list as a spreadsheet, one row per resource
OPERATING_PLAN.md                 the daily window, the week, the calendar, the deep work metric
KAIJU.md, kaiju/REQUIREMENTS.md   hand-written code rules; every Kaiju pass or fail condition
roboprep/kaiju.py                 Kaiju runner: live progress, logs in work/
roboprep/kaiju_packs/<lab>.py     built-in Kaiju packs (graders: do not open before you pass)
kaiju/mine/<LAB>.py               my own Kaiju requirements (copy kaiju/mine/TEMPLATE.py)
tracking/                         deep work log, interview bank and log, deliverables
tools/scoreboard.py               the weekly numbers from tracking/ (tests: tools/test_scoreboard.py)
tools/kaiju_list.py               rebuild kaiju/REQUIREMENTS.md
OPEN_SOURCE.md, CLASS_PROJECTS.md, VISION.md   project notes
tools/run_all.py                  run notebooks headless (blank labs, or answer keys with --keys)
tools/index.py                    rebuild the schedule and coverage after adding or renaming a lab
tools/coverage.py                 prep sheet coverage of the class projects plus labs; refreshes CLASS_PROJECTS.md
```

## License

GPL-3.0. See [LICENSE](LICENSE).
