# Robotics daily labs

60 small daily labs that cover the robotics-relevant concepts of the Skill Hub of the robotics prep sheet (167 of its 232 concepts; the rest were cut on purpose, see PLAN.md) plus a ROS 2 track. Each lab is a Google Colab notebook:

| Part | What it is |
|---|---|
| Map | the concept as tables, diagrams and LaTeX math |
| Tasks | stubs you fill in, each followed by `lab.check(...)`, an automatic grader |
| Math checkpoint | numeric answers, `lab.answer(...)` |
| Concept checkpoint | one multiple choice, one written explanation scored against a rubric |
| Score | `lab.score()` prints one line: code, math, concept, hints, minutes, score out of 10 |

Bloom levels 1 to 5 are tagged on every checkpoint question.

## How to use this repository (read this first)

Four kinds of work, each with its own way of proving it is done. Do them in this order for every topic:

| Step | Where | What you do | How you know it worked |
|---|---|---|---|
| 1. Daily lab (guided pass) | `labs/<track>/` in Colab, order in [SCHEDULE.md](SCHEDULE.md) | Cold attempt: notes closed, no AI, no internet. Fill the stubs, run the checks. | `lab.score()` prints a score out of 10 (code 4, math 3, concept 3). A hinted attempt is logged as hinted. |
| 2. Sprint lab (build from scratch) | `sprint/S01` to `S20` | Read the folder's README (language, where it runs, **Done when**). Put your code and your own tests in the same folder. | Run your own command and measure the number in the **Done when** line. Where the line names a reference (SciPy, OpenCV, python-control), compare against it. |
| 3. Embedded mini project | `embedded/EMB01` to `EMB21` | Same as the sprint labs, on Renode or the board. | Measured numbers from Renode output, logic analyzer capture or a timing log. |
| 4. Capstone (robot project) | `capstones/CAP01` to `CAP14` | Uses the sprint labs you built. Simulation first, hardware after. | Success rate over the number of trials in the **Done when** line, counted from simulation ground truth or hardware logs. Save the logs and a demo video. |
| Daily drills | `drills/LOG.md` | Interview questions, flashcards and data structures. One line a day: date, block, done, missed, one thing to re-drill. | The log itself. |

### Where to check your results

- **Daily labs:** the graders in `roboprep/checks/` run when you call `lab.check(...)`. They hold the expected values, so do not open them before you score. The score line at the bottom of the notebook is the record; keep your saved Colab copy.
- **Sprint labs, embedded projects and capstones have no automatic grader.** The check is the **Done when** line in the folder's README. You run your own command, read the number, and write three things in `RESULT.md` in the same folder: the command, the measured result, and `Done-when line met: yes` or `no`. A row counts as finished only when that last line says `yes`.
- **Capstone results** also need a demo video link in `RESULT.md`. The capstone README states the trial count (for example CAP03 counts successes over 50 trials, and CAP07 counts 50 trials using estimated pose instead of ground truth, with behavior cloning and DAgger first).
- **Project Storm work (CAP09):** the team repository's own tests and your metrics harness are the check. Link the pull request and the demo video in `RESULT.md`.
- **Checking the graders themselves:** `python tools/run_all.py --keys ../robotics-daily-labs-solutions/answer_key` runs the answer keys against the graders (every check should pass, 10 of 10). It proves the graders work, not that your code does.

### Counting your progress

Finished rows are the ones whose `RESULT.md` ends with `Done-when line met: yes`:

```bash
for d in sprint embedded capstones; do
  echo "$d: $(grep -lE 'met: yes[[:space:]]*$' $d/*/RESULT.md 2>/dev/null | wc -l) finished of $(ls -d $d/*/ | wc -l)"
done
```

### Getting the most out of it

1. Do the daily lab first, then the sprint lab it feeds (the table in [PLAN.md](PLAN.md) shows which lab feeds which). Never skip the cold attempt.
2. Write the measured number down the same day. A number without a command is not a result.
3. Put a demo clip and the measured number at the top of each finished folder's `RESULT.md`. An interviewer opening the repository should see numbers within one click.
4. Log the drills every day, even a short one, so the commit history shows consistency.
5. The answer keys live in the private repository. Keep them there.
6. `CURRICULUM.md` rows marked **missing** are concepts with no lab. They were cut on purpose (list in PLAN.md). To add one, follow "Adding harder levels" below, or restore a cut lab with `git checkout <commit> -- <path>`.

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
sprint/S01..S20                   labs you build from scratch (README spec + RESULT.md); see PLAN.md
embedded/EMB01..EMB21             embedded mini projects (README spec + RESULT.md)
capstones/CAP01..CAP14            robot projects (README spec + RESULT.md with a demo video link)
drills/LOG.md                     one line a day for interview questions, flashcards, data structures
work/                             scratch folder made by tools/run_all.py; ignored by git
roboprep/c/include/<lab>.h        C++ declarations for each lab
curriculum/concepts.csv           the 232 Skill Hub concepts (167 covered by the labs)
curriculum/labs.csv               lab list for importing into the sheet
SCHEDULE.md, CURRICULUM.md        generated by tools/index.py from the notebooks' metadata
tools/run_all.py                  run notebooks headless (blank labs, or answer keys with --keys)
tools/index.py                    rebuild the schedule and coverage after adding or renaming a lab
```

## License

GPL-3.0. See [LICENSE](LICENSE).
