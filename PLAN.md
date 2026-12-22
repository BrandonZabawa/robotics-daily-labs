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
| `labs/` | 78 daily labs (78.0 hours; 16 fill AI and middle-layer gaps, and M05 and M06 were restored on Dec 14), the guided pass before each sprint lab | C01 to X04 | unchanged | graded Colab notebooks |
| `sprint/` | Section 3 AI and middle-layer labs | S1 to S20 | S01 to S20 | spec and stubs; you build from scratch (S04 has Python and C++ skeletons) |
| `embedded/` | Section 2 embedded mini projects (RoboCloud Hub phase 2 embedded lessons plus deeper material) | E1 to E21 | EMB01 to EMB21 | spec only |
| `capstones/` | Section 1 robot projects | R1 to R14 | CAP01 to CAP14 | spec only |
| `drills/` | 30 minute daily block of interview questions from the RoboCloud Hub lessons you are covering | none | none | log only |

The spring class projects replace some capstones, so nothing is built twice. The list is in `CLASS_PROJECTS.md`.

Folder IDs differ from workbook IDs on purpose: the daily labs already use the IDs E01 and R01 to R08, so the plan items use the prefixes `EMB` and `CAP`.

## Embedded coverage of the RoboCloud Hub embedded course

EMB01 microcontrollers; EMB02 to EMB04 protocols (I2C, SPI, CAN FD); EMB05 and EMB06 real-time operating system and concurrency; EMB07 and EMB08 interrupts and direct memory access; EMB09 power management; EMB10 wireless telemetry; EMB11 to EMB13 motor drivers; EMB14 sensor fusion; EMB15 bootloaders; EMB16 to EMB19 debugging and the controller board capstone; EMB20 micro-ROS; EMB21 embedded Linux image. Logic analyzer work is inside EMB03, EMB04 and EMB13.

## AI and middle-layer coverage (RoboCloud Hub phases 1 to 4)

Do the daily labs first as the guided pass, then build the sprint lab from scratch, then the capstone uses it.

| Site topic | Daily labs (guided) | Sprint lab | Capstone |
|---|---|---|---|
| Math and coordinate frames | E01 | S01 | |
| ROS 2 fundamentals, launch, actions, tf2 | ROS01 to ROS07, ROS09 | S10 (clean-container bring-up) | CAP01 |
| Simulation and URDF | ROS05 | S05 | CAP02 |
| Kinematics and dynamics | P01 | S06, S18 | CAP03 |
| Computer vision and calibration | E06, E07 | S04, S07, S19 | CAP03, CAP04 |
| Sensor fusion and state estimation | E02 to E05 | S08, S11 | |
| SLAM and navigation | E08, E09, P02 | S02, S12, S16 | CAP02 |
| Manipulation and planning | P01, P03, ROS08 | S13 | CAP03, CAP04 |
| Control | M03, M04, P04, ROS10 | S14 | |
| Reinforcement and imitation learning | P05, P06, P11, P16, P17 | S09, S20 | CAP05 |
| Robot foundation models | P05, P09, P10, P12, P15, X01 to X04 | S15 | |
| World models | P13 | none | CAP06 |
| Testing, safety and deployment | RS06, RS07, ROS09 | S03, S10, S16, S17 | |
| Neuromorphic and event cameras | none | none | skipped |

Known gaps: none left in the AI topics since P09 to P13 and P15 to P17 were added (diffusion policy P10, ACT P15, vision-language-action models P12, world models P13). Neuromorphic vision is out of the plan.

## Backburner

- CAP13 Bangboo: most costly and labor intensive project; not scheduled, no hours budgeted.
- CAP11 Super-AV-Racer, CAP12 Ghost drone, CAP14 ZDog: after week 26, undefined.

## Not in this repository

- O1 controller-box (pure C) and O2 Game OS (pure C): move to the C repository.
- Reference solutions: private repository `robotics-daily-labs-solutions`.

## Cut daily labs (kept in git history, not in the plan)

17 daily labs were removed on Dec 9, 2026 because they sit outside the robotics interview prep: D05 (I3C), D09 (CANopen), D10 (J1939 and diagnostics), D11 (Modbus), D13 (robot Ethernet), M05 (motion profiles), M06 (axis supervision), R06 (Yocto II), R07 (multicore Linux), R08 (heterogeneous cores), R09 (power and partitioning), RS02 (MISRA C and traceability), RS05 (self-tests), H01 (temperature measurement), H03 (clock trees), X03 (GPU execution model), MAP01 (bus and compute selection maps). Their notebooks, graders and answer keys are in the commit before the trim. Restore one with `git checkout <commit> -- <path>`. M05 and M06 were restored on Dec 14, 2026, so 15 remain removed.

Concept coverage is now 167 of the 232 Skill Hub concepts; the list of uncovered ones is in CURRICULUM.md. That is intended: the plan targets the robotics interview material, not every concept.
