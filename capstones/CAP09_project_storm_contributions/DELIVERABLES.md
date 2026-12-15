# Project Storm navigation and arm deliverables

- Team repository: `RoboticsClubatUCF/Project-STORM`, team branch `tt/navigation-refactor`
- Arm: `src/storm_arm` on team branch `sv/robotic-arm` (3 joints, one commit on top of the navigation branch). `devsamuelv/ros-jazzy-moveit2` is the separate SO-101 version, for reference
- Window: Tuesday December 15, 2026 to Monday January 11, 2027 (1 week navigation, 1 week DAgger training pipeline, 2 weeks rover and arm)
- Promised to my teammate by December 28: navigation fixes and the DAgger training pipeline
- Goal (Mark 0, simulation only): the rover drives to a goal, stops, and the arm moves to a preset pose

## Rules
- I write the diagnostic tests (in `devscripts/personal/`) and the fix, on my own branch.
- No pushes, merges or pull requests to the team repository unless I say so.
- Evidence means a repeatable command and its output, a screenshot, a log line or a measured number.

## Week 1 (December 15 to 21): fix the main Nav2 issues
- [ ] Make my own branch from the team branch and open the Jazzy devcontainer
- [ ] Reread the assigned issue; write expected versus observed behavior
- [ ] Reproduce in Gazebo Harmonic with one fixed goal, at least 2 of 3 tries
- [ ] List candidate causes and what a test for each should check
- [ ] Write and run my tests, with `truth_pose` on and off
- [ ] Day 4 checkpoint (Friday December 18): one cause named, or ask for review
- [ ] Make the smallest fix on my branch and keep the test as a regression test
- [ ] Record before and after on a fixed goal set: success rate, time to goal, collisions
- [ ] Check N-09 and N-10
- [ ] Send the summary to the captain

## Week 2 (December 22 to 28): DAgger training pipeline (promised to my teammate)
Nav2 is the teacher, so it has to work first: the student copies its mistakes.
- [ ] Check whether Storm already has a teacher and student loop
- [ ] Decide what the student drives (suggested: only the final approach)
- [ ] Run simulations headless from one script with fixed seeds, split into training and held-out maps
- [ ] Time one run and set the number of runs per round from that
- [ ] Record the Nav2 baseline: success rate, time to goal, path length, collisions
- [ ] Put the student behind `collision_monitor` (see N-10)
- [ ] Log observation and command pairs from Nav2, then train a behavior cloning student
- [ ] DAgger rounds 1 to 3: student drives, Nav2 labels, retrain, score
- [ ] Compare behavior cloning, DAgger and Nav2 on the held-out maps

## Weeks 3 and 4 (December 29 to January 11): rover and arm
- [ ] Bring `src/storm_arm` into my branch; its own demo launches and plans
- [ ] Confirm with the captain that this 3-joint arm is the one to use
- [ ] Mount the arm on the rover model and check the transform tree
- [ ] Give the arm links mass and inertia (none are defined now)
- [ ] Run the arm in Gazebo instead of mock hardware, under one controller manager
- [ ] Point MoveIt at the combined model; the arm does not plan through the rover body
- [ ] Sequence by hand (by January 4): drive, stop, arm to preset pose
- [ ] One launch command and one script run the whole sequence
- [ ] Arm stays folded while driving; no drive commands while the arm moves
- [ ] At least 8 of 10 runs succeed
- [ ] Write down known problems, record a demo clip and send it to the captain
- [ ] Stretch, only after 8 of 10: camera sees a target and the arm points at it

## Where I left off
- [ ] U-shaped box run succeeded slowly; other obstacle runs aborted. Fill the obstacle table to find the pattern
- [ ] Rover sometimes pinned against a wall, rotating in place
- [ ] Smoke mission timed out on leg 1; run it in the other `truth_pose` mode

## Findings to check (unconfirmed leads, beyond the scheduled days)

| Check | ID | Lead | Evidence needed |
|---|---|---|---|
| [ ] | N-09 | Nav2 lifecycle startup sometimes fails | At least 1 of 5 to 10 launches has an inactive node |
| [ ] | N-10 | Arena profile has no collision monitor | Present in URC profile, missing in arena |
| [ ] | N-13 | `build.sh` forces the CAN driver on | `build.sh` fails where plain colcon succeeds |
| [ ] | N-05 | Missions need true pose | Succeeds with true pose, fails the arrival check without, or drift grows |
| [ ] | N-06 | Skid steer modeled as differential drive | Heading error over about 10 degrees after a spin, or over 0.2 m in 5 m |
| [ ] | N-07 | IMU and GPS not fused | No filter subscribes to `/imu/data` or `/gps/fix` |
| [ ] | N-01 | Lidar blind within 1 m | Box missing from `/scan` and costmap at 0.8 m, present at 1.5 m |
| [ ] | N-02 | Obstacles may be erased up close | Box on costmap at 2 to 3 m, gone within about 1 m |
| [ ] | N-03 | Low rocks may be invisible | 0.2 m box missing from scan, map and costmap |
| [ ] | N-08 | SLAM settings versus sensor | Map smears or jumps on a long URC run without true pose |
| [ ] | N-04 | Ground filter publishes nothing when plane fit fails | Log or measurement from rough terrain |
| [ ] | N-11 | Speed limits set in 4 places | List the places |
| [ ] | N-12 | Cannot drive backward | Reverse only happens through backup recovery |
| [ ] | N-14 | Root Dockerfile and `deploy.sh` bugs | Ask the lead before changing |
| [ ] | N-15 | Navigation tests only check settings values | List what is untested |

Week 1 covers N-09 and N-10. Later batch order: N-13, then N-05 to N-07, then N-01 to N-03, then N-08 and N-04.

Obstacle table columns: obstacle, height, on map, on costmap, goal distance, result, time, log line before result.

## Later (not in this window)
- [ ] Fuller metrics: recoveries, position and heading error, localization error
- [ ] Remaining findings N-01 to N-08 and N-11 to N-15
- [ ] Compare DWB, MPPI and the learned policy on the same seeds, with domain randomization
- [ ] Next version: try Action Chunking with Transformers and Diffusion Policy against the DAgger student on the same seeds (Diffusion Policy needs lead approval)
- [ ] Deploy behind an off-by-default flag, shadow mode first, then staged real-robot rollout
- [ ] N-16 full mission sequencer (weeks 3 and 4 only build a simple script)
- [ ] N-18 `twist_mux`
- [ ] N-19 Jetson compute budget
- [ ] Consider: GPS. `storm_mission` already plans GNSS waypoint missions (`docs/GNSS_WAYPOINTS.md`) but uses the simulator's true pose; fusing GNSS with the inertial measurement unit builds on N-07. Ask the captain who owns it first
