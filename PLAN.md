# Plan map

How this repository maps to the 26-week robotics preparation plan (workbook: Robotics Prep Plan.xlsx).

## Language rule (strict)

| Work | Language | Lives in |
|---|---|---|
| Robotics (everything in this repository) | C++17 or Python 3 | this repository |
| Non-robotics projects (Game OS, controller-box) | C only | a separate C repository (not created yet) |
| Not influenced by robotics | not here | other repositories |

`.c` files are refused by the graders in this repository. Exceptions: the Yocto and kernel-module file names `hello.c` and `rdl_led.c`, which the Linux build system requires.

## Folders

| Folder | Plan rows | Workbook ID | Folder ID | Contents |
|---|---|---|---|---|
| `labs/` | 77 daily labs (not yet inside the 483.6 hour plan) | C01 to X04 | unchanged | graded Colab notebooks |
| `sprint/` | Section 3 sprint labs | S1 to S17 | S01 to S17 | spec and stubs; you build from scratch |
| `embedded/` | Section 2 embedded mini projects (robotics only) | E1 to E8 | EMB01 to EMB08 | spec only |
| `capstones/` | Section 1 robot projects | R1 to R14 | CAP01 to CAP14 | spec only |
| `drills/` | 65 minute daily block | none | none | log only |

Folder IDs differ from workbook IDs on purpose: the daily labs already use the IDs E01 and R01 to R08, so the plan items use the prefixes `EMB` and `CAP`.

## Cut from the plan

The classical embedded mini projects that do not feed a robot (interrupt stopwatch, crash reporter, SPI flash logger, Pathfinder RTOS replica, secure bootloader, firmware test rig, code standards audit, lock-free queue, battery sensor node, mini Linux image) are not in this repository. The daily labs C07, R02, RS01 to RS04 still teach their concepts.

## Backburner

- CAP13 Bangboo: most costly and labor intensive project; not scheduled, no hours budgeted.
- CAP11 Super-AV-Racer, CAP12 Ghost drone, CAP14 ZDog: after week 26, undefined.

## Not in this repository

- O1 controller-box (pure C) and O2 Game OS (pure C): move to the C repository.
- Reference solutions: private repository `robotics-daily-labs-solutions`.
