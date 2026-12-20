# Kaiju rules

This is the Kaiju Robotics Prep Repo: insanely challenging, rewarding, and built so the only way through is to adapt. From December 20, 2026, every line of lab code is written by hand.

## Are the labs small enough to write by hand?
Yes. Measured across the 78 notebooks:

| What I write per lab | Median | Largest |
|---|---|---|
| Functions to implement (stubs that raise NotImplementedError) | 3 | 7 (E01, X02) |
| TODO marks | 5 | 17 |
| Files written by the notebook | 1 | 5 |

## The rules
1. Hand mode (default): I type every line. No AI, no AI autocomplete, no pasted code. Library documentation for a function's signature is allowed after the cold attempt.
2. Silent mode (periods I set in advance, logged in `tracking/deliverables.csv`): no documentation, no internet, no AI. Only my notes and my tests.
3. Order for every function:
   1. Pseudocode in a comment block, detailed enough to translate line by line.
   2. My own tests before the code: inputs, expected outputs, the pass or fail condition, written in `kaiju/mine/<LAB>.py` (copy `kaiju/mine/TEMPLATE.py`).
   3. The code, by hand.
   4. Run `lab.check(...)`, then `kaiju.run("<LAB>", globals())`.
   5. Log every failure (the runner does it) and fix by reading my own output, not by asking.
4. Review only after everything I can see passes. I paste the code, my test log and what I suspect is still wrong, and ask what I missed. The review names problems and where they are; it does not rewrite the code.
5. If I cannot write a function from pseudocode, the pseudocode is not done yet. Go back to step 3.1.

## Running the requirements
In the lab notebook, after the functions are defined:

```python
from roboprep import kaiju
kaiju.run("E01", globals(), level=1)              # climb: level 1 first
kaiju.run("E01", globals())                       # all levels
kaiju.run("E01", globals(), only="E01-19", trial=7)   # replay one failing condition
```

What it shows while it runs: a line per requirement with PASS or FAIL, conditions passed out of conditions run, and the first failing input. At the end: totals per level, what to fix first, the replay command, and the climb chart of the last runs.

What it keeps: `work/<LAB>/kaiju_runs.csv` (every requirement of every run, with its first failure) and `work/kaiju_history.csv` (one row per run). Those files are the record of where mistakes were caught and how the pass rate climbed.

Levels:
- Level 1: what the lab asks, run hundreds of times on random cases.
- Level 2: contracts and edge cases: inputs as lists or arrays, inputs never modified, boundaries, degenerate cases.
- Level 3: beyond the lab: singular configurations, rounding past a function's domain, size and speed.

The plain-language list of every condition: `kaiju/REQUIREMENTS.md` (rebuild it with `python tools/kaiju_list.py`). The pack files in `roboprep/kaiju_packs/` are graders; like `roboprep/checks/`, don't open them before you pass.

## Packs so far

| Lab | Requirements | Conditions |
|---|---|---|
| E01 Transforms and quaternions | 19 | 4,400 |
| P01 Kinematics and Jacobians | 16 | 4,501 |
| P02 Configuration space and A* | 16 | 2,803 |
| P14 Statistics for robot evaluation | 15 | 5,392 |
| ROS03 Quality of service | 3 | 562 |
| Total | 69 | 17,658 |

How the packs were checked: a correct solution, kept outside this repository, passes all 17,658 conditions. Common bugs each get caught: the inverse transform built with R instead of its transpose, a quaternion stored with w first, a product in the wrong order, a Jacobian with one sign flipped, a pseudo-inverse step instead of a damped one, square instead of round inflation, an inadmissible heuristic, the Wald interval instead of Wilson, a binomial test in floating point that overflows, and a missing deadline treated as zero. The formulas in each lab's hints pass levels 1 and 2 and fail only at level 3.

Next packs: the Storm labs P03, ROS05 and ROS11, then P05. My own requirements count from the start: at least 10 per lab in `kaiju/mine/`.

## Later
- Design patterns (the Gang of Four book) once the labs are done.
- Kaiju certifications as a product idea: `VISION.md`.
