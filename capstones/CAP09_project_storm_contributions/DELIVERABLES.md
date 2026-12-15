# Project Storm navigation deliverables

- Team repository: `RoboticsClubatUCF/Project-STORM`, team branch `tt/navigation-refactor`
- Sprint: Monday December 14, 2026 to Friday January 1, 2027
- Source: my preparation recap and 3-week schedule (December 9, 2026)

## Rules
- I write the diagnostic tests (in `devscripts/personal/`) and the fix, on my own branch.
- No pushes, merges or pull requests to the team repository unless I say so.
- Evidence means a repeatable command and its output, a screenshot, a log line or a measured number.

## Week 1 (December 14 to 18): diagnose the assigned Nav2 bug
- [ ] Make my own branch from the team branch and open the Jazzy devcontainer
- [ ] Reread the assigned issue; write expected versus observed behavior
- [ ] Reproduce in Gazebo Harmonic with one fixed goal, at least 2 of 3 tries
- [ ] Record the exact steps and what Nav2 logs
- [ ] List candidate causes and what a test for each should check
- [ ] Write and run my tests, with `truth_pose` on and off
- [ ] Log cause, check and result, then bring the write-up for review

## Week 2 (December 21 to 25): fix and measure
- [ ] Narrow to one cause and write why the others are ruled out
- [ ] Make the smallest fix on my branch
- [ ] Rerun my test, one unrelated test and the fixed goal set
- [ ] Keep the test as a regression test
- [ ] Build the metrics harness: success rate, time to goal, path length, recoveries, collisions, final position and heading error, localization error
- [ ] Fixed scenarios and seeds with `truth_pose:=false`, split into training and held-out maps
- [ ] Record the Nav2 baseline

## Week 3 (December 28 to January 1): teacher and student
- [ ] Decide what the student drives (see "Open decision")
- [ ] Check whether Storm already has a teacher-student loop
- [ ] Put the student behind `collision_monitor` (the arena profile has none, see N-10)
- [ ] Log observation and command pairs from Nav2 on the training maps
- [ ] Train a behavior cloning student and score it on the held-out maps
- [ ] DAgger rounds 1 to 3: student drives, Nav2 labels, retrain, score
- [ ] Compare behavior cloning, DAgger and Nav2
- [ ] Record a demo clip and write up the results

## Open decision
The schedule has the student learn driving from Nav2. Design version 2 keeps Nav2 for long-range driving and limits the learned policy to the final approach and arm.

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

Batch order: N-09, N-10, N-13, then N-05 to N-07, then N-01 to N-03, then N-08 and N-04.

Obstacle table columns: obstacle, height, on map, on costmap, goal distance, result, time, log line before result.

## Report
- [ ] Summary table with likely causes
- [ ] Send it to the captain; ask about priorities and deliberate settings

## Later (not in this sprint)
- [ ] Compare DWB, MPPI and the learned policy on the same seeds, with domain randomization
- [ ] Action Chunking with Transformers; Diffusion Policy only with lead approval
- [ ] Deploy behind an off-by-default flag, shadow mode first, then staged real-robot rollout
- [ ] N-16 mission sequencer
- [ ] N-17 arm in the robot model (MoveIt 2 integration)
- [ ] N-18 `twist_mux`
- [ ] N-19 Jetson compute budget
- [ ] Consider: GPS waypoint navigation (latitude and longitude to Nav2 goals in meters, fused with odometry and the inertial measurement unit; builds on N-07). Ask the captain who owns GPS first
