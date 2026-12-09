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
| `embedded/` | Section 2 embedded mini projects (RoboCloud Hub phase 2 embedded lessons plus deeper material) | E1 to E21 | EMB01 to EMB21 | spec only |
| `capstones/` | Section 1 robot projects | R1 to R14 | CAP01 to CAP14 | spec only |
| `drills/` | 65 minute daily block | none | none | log only |

Folder IDs differ from workbook IDs on purpose: the daily labs already use the IDs E01 and R01 to R08, so the plan items use the prefixes `EMB` and `CAP`.

## Embedded coverage of the RoboCloud Hub embedded course

EMB01 microcontrollers; EMB02 to EMB04 protocols (I2C, SPI, CAN FD); EMB05 and EMB06 real-time operating system and concurrency; EMB07 and EMB08 interrupts and direct memory access; EMB09 power management; EMB10 wireless telemetry; EMB11 to EMB13 motor drivers; EMB14 sensor fusion; EMB15 bootloaders; EMB16 to EMB19 debugging and the controller board capstone; EMB20 micro-ROS; EMB21 embedded Linux image. Logic analyzer work is inside EMB03, EMB04 and EMB13.

## Backburner

- CAP13 Bangboo: most costly and labor intensive project; not scheduled, no hours budgeted.
- CAP11 Super-AV-Racer, CAP12 Ghost drone, CAP14 ZDog: after week 26, undefined.

## Not in this repository

- O1 controller-box (pure C) and O2 Game OS (pure C): move to the C repository.
- Reference solutions: private repository `robotics-daily-labs-solutions`.
