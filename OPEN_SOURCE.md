# Open-source projects to study, test and extend (from RoboCloud Hub)

The RoboCloud Hub open-source page (robocloudhub.tech/open-source, checked December 20, 2026) lists 46 repositories by Darsh Menon. This file picks the five biggest ones plus the small diagnosis tools that match Storm's two phases. Numbers come from shallow clones made December 20, 2026.

How to work them (Kaiju rules apply, `KAIJU.md`):
- One project at a time, and only after the labs listed for it.
- Write the tests by hand before reading how the project's own tests do it. Run them, log what failed, then compare.
- Work in your own fork. Before a pull request: read the project's contributing notes, open an issue for anything bigger than docs, keep each pull request small.
- Nothing from Project Storm goes into a public repository without the captain's okay. Storm tie-ins below are about shared concepts and tools, never about the assigned bug's cause.
- Hours are rough first estimates for one task; log the real number in `tracking/deliverables.csv`.

## Size and tests

| Repository | What it is | Files | Python | C++ | Test files | Test functions | Last commit |
|---|---|---|---|---|---|---|---|
| pickplace-rl-mobile-manipulator (ARES) | UR3 and Robotiq gripper on a differential-drive base; whole-body control, behavior cloning, DAgger | (15,756 lines of Python in the main package) | | | 42 own | 907 with vendored MoveIt Task Constructor tests | Dec 20, 2026 |
| rosnav | Nav2 and SLAM stack for Humble and Jazzy: 4 SLAM back ends, 4 controllers, EKF or UKF, fleets, benchmarks | 892 | 350 | 1 | 107 | 782 | Dec 19, 2026 |
| UR3_ROS2_PICK_AND_PLACE | MoveIt Task Constructor pick and place from a depth cloud in Gazebo Harmonic | 2,337 | 435 | 229 | 286 (vendored included) | 1,066 (vendored included) | Dec 20, 2026 |
| quadruped-robotics-stack | CHAMP gaits, Quad-SDK model predictive control, MuJoCo PPO walkers for Go2 | 2,812 | 280 | 759 | 85 (vendored included) | 144 | Dec 19, 2026 |
| ur-arm-rl | MuJoCo Soft Actor-Critic for a UR5e: reach, pick and place, peg-in-hole, multi-arm | 260 | 42 | 0 | 1 | 6 | Dec 19, 2026 |

The biggest testing gap: ur-arm-rl, 6 test functions for 42 Python files and 6 environments.

## 1. ARES: pickplace-rl-mobile-manipulator
Labs first: P01, P05, P14, P17, RS06, RS07, ROS11.

What it uses: weighted damped least squares over 8 velocity variables (6 arm joints, base forward speed, base turn rate) with weights 0.02 for the arm and 2.0 and 10.0 for the base, damping 0.001 and a null-space posture pull; a 46-number observation and a 9-number action; a behavior tree NavigateToPose, VerifyArrival, Pick, VerifyPlace, Return; Nav2 with DWB and NavFn.

Its published results (good test targets): scripted controller 400 of 400; behavior cloning 512 of 600; DAgger 188 versus 178 of 200 on the cube-judged metric (McNemar p 0.11, not significant); under randomization the controller 64 of 100 against DAgger 25 of 100; base stopping 27 of 30 at 2 centimeters of stop error but 2 of 30 at 3 centimeters.

Tests to write (by hand):
- Whole-body controller properties on 1,000 random states: the step reduces task error to first order; the null-space term changes no end-effector velocity (Jacobian times null-space projector is zero); raising a base weight moves the base less (P01, P17). About 6 hours.
- Observation and action contract: every one of the 46 observation entries has a name, unit and range, checked over recorded episodes; the 9 actions stay inside their bounds (P05). About 4 hours.
- Behavior tree failure paths: force each node to fail and check the tree's final status and that the arm never moves before VerifyArrival succeeds (RS06, RS07). About 5 hours.
- A paired-seed regression gate: a change may not lose more than a set number of successes on the same seeds, judged with Wilson intervals and McNemar's test (P14). About 4 hours.

Not implemented yet, to try yourself:
- Close the 2 versus 3 centimeter cliff: a residual correction on the pre-grasp pose or a stop-error curriculum, compared on paired seeds (P17, P06).
- DAgger under randomization (25 of 100): randomized demonstrations plus action chunking, compared against the controller (P06, P09, P15).
- Their own first contributions: a smaller Gazebo test world, documented reward weights, a training smoke-test command.

Storm tie-in: the same Nav2 family (DWB, NavFn, max_vel_x 0.3) and the same "verify arrival before the arm moves" interlock that Storm's Phase 2 needs.

## 2. rosnav
Labs first: ROS01 to ROS06, ROS11, E03 to E05, E08, E09, E11, P02, P14, RS07.

What it uses: SLAM Toolbox, RTAB-Map, ORB-SLAM3 and Cartographer; DWB, MPPI, Regulated Pure Pursuit and MPC controllers; EKF or UKF odometry; frontier exploration with Hungarian goal allocation; map merging; `benchmark.py` for navigation, accuracy and SLAM comparisons.

Tests to write (read the matching file in `src/rosnav_bot/test` only after yours run):
- Goal allocation optimality: for up to 6 robots and 6 frontiers, the Hungarian assignment's total cost equals brute force on 1,000 random cases. About 3 hours.
- Filter consistency: EKF and UKF on simulated runs keep the normalized estimation error squared inside its chi-square bounds (E03 to E05). About 8 hours.
- Lifecycle bring-up: every lifecycle node reaches active within a time limit in a launch test (ROS06). About 4 hours.
- Controller comparison with statistics: DWB, MPPI and Regulated Pure Pursuit on the same goal seeds, success with Wilson intervals and paired McNemar tests added to the benchmark report (P14). About 6 hours.

Not implemented yet, to try yourself: their first contributions (a one-command demo setup, the map-saving flow, Nav2 parameter notes); a controller comparison report that states which differences are significant.

Storm tie-in: Storm runs Nav2 with DWB, NavFn, SLAM Toolbox, AMCL and a collision monitor. Reading `test_collision_monitor.py` after ROS11 shows how a collision monitor is tested in isolation.

## 3. UR3_ROS2_PICK_AND_PLACE
Labs first: ROS05, ROS08, ROS12, P03, E10, P08, E12, P14, RS07.

What it uses: MoveIt Task Constructor planned from the depth cloud, `gz_ros2_control` built from source, four gripper options, behavior-tree and language-model task planners, demo recording for behavior cloning.

Tests to write:
- Trajectory timing: every time-parameterized trajectory respects velocity and acceleration limits (finite differences at the sample rate) and starts and ends at rest (P03, ROS12). About 4 hours.
- One trial scorer for every benchmark: object pose before and after, flagging false successes and empty grasps; unit-tested on made-up poses. This is item 1 on their own list. About 6 hours.
- Planning-scene padding: target objects are never inflated; neighbors always are. About 3 hours.

Not implemented yet (their Future Scope list, December 2026): stop before contact, add the obstacle to the planning scene and replan from the stop pose (item 4); close the last centimeters with the visual servo they already have, A/B on the same seeds for cycle time and the 20 millimeter place rate (item 6); the fused point cloud as collision geometry for neighbors (item 3).

Storm tie-in: Phase 2 needs exactly this pattern: MoveIt 2 on a ros2_control arm in Gazebo under a single controller manager. Read their launch files after ROS08 and ROS12.

## 4. ur-arm-rl (the testing gap)
Labs first: P06, P11, P14, P16, P17, M03, M04.

What it uses: Soft Actor-Critic from Stable-Baselines3, domain randomization, an automatic curriculum, multi-arm shared policies, peg-in-hole with impedance control.

Tests to write (the main job here):
- Environment contract for each of the 6 environments: reset returns an observation inside the observation space; step returns five values; observations and rewards are finite; the same seed with the same actions gives the same first 100 steps; actions outside the bounds are clipped; episodes stop at the time limit. About 8 hours for all six.
- Domain randomization: over 1,000 resets every randomized value stays inside its documented range. About 3 hours.
- Reward checks: reach reward rises as the gripper gets closer; a success bonus is paid once per episode. About 3 hours.

Not implemented yet (their Limits section): why the spiral search drops to 7 of 20 at 5 millimeters; spiral search fails at a stiffness of 1,200 newtons per meter; residual reinforcement learning on the impedance controller; learned variable gains. Sweep with 20 or more trials per cell and Wilson intervals before claiming a fix (P14).

Class tie-in: EEL 6812 and CAP 5610 (`CLASS_PROJECTS.md`).

## 5. quadruped-robotics-stack
Labs first: P04, P06, P11, P13, M03, E04, X04, P14.

What it uses: CHAMP gaits, Quad-SDK model predictive control, MuJoCo PPO with a trot prior, terrain curricula, policy export.

Tests to write:
- Command tracking: commanded versus achieved velocity as a regression number (their roadmap reports about 25% of a 0.25 meters per second command on the Gazebo back end). About 4 hours.
- Heading drift: yaw drift per minute with a zero turn command (the Gazebo walker drifts and falls within about a minute). About 3 hours.
- Export round trip: the exported policy gives the same actions as the training policy on 1,000 recorded observations (X04). About 4 hours.

Not implemented yet (their Known Limitations and Roadmap): turning and stopping are untrained; walking and arm reaching were never learned together; the arm is decorative; a yaw controller around the policy for heading hold (M03).

Personal tie-in: ZDog, and the teacher-student option in `CLASS_PROJECTS.md`.

## Small diagnosis tools for Storm's phases
Use these as cross-checks after writing your own diagnosis, never before; Storm rule: I write my own diagnostic tests.

| Phase | Tool (from the RoboCloud page) | Task |
|---|---|---|
| 1 | nav2_doctor: attaches read-only to a running Nav2 stack and names a one-line cause; 164 test functions | Study its tests after ROS11. Its roadmap lists a live Jazzy test, a map-distortion check and tying `/rosout` lines to findings; build the Jazzy test on a public world, not Storm's |
| 1 | ros2-doctor-bench: scores nav2_doctor and armdoc on synthetic faults (10 of 10 detected, 0 of 4 false alarms in its own run) | Add one missed-fault case: learn how to write a fault scenario with an expected finding |
| 1 | run_hygiene: lock a pass rule before a run, catch a frozen probe afterwards | Adopt the habit: the pass rule is written before the run, like the prediction rule in DELIVERABLES.md |
| 2 | armdoc: READY or NOT READY pre-flight for a ros2_control and MoveIt 2 arm | Run on your own sample arm after ROS08 |
| 2 | armchaos: freeze, delay, add noise to or NaN the joint states, or deactivate a controller | Fault tests for the Phase 2 interlock (RS06) |
| 2 | reachlens: reachability and inverse kinematics success maps in MuJoCo | A reach map for a 3-joint arm shows which preset poses exist at all (P01) |
| 2 | trajlens: jerk, smoothness and limit margins from CSV or rosbag2 | Score planned against executed trajectories (ROS09, ROS12) |

## Order
1. Break season: read-only study of nav2_doctor's tests and rosnav's collision monitor tests, after ROS11. No contributions until Storm Phase 1 is done.
2. After Phase 1: ARES, alongside Storm Phase 2.
3. Class season: ur-arm-rl's test suite or the quadruped stack, whichever matches the EEL 6812 project.
4. Later: UR3_ROS2_PICK_AND_PLACE, alongside CAP 5610 if the project is a grasp network.
