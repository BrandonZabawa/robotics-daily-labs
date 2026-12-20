# Project Storm navigation and arm deliverables

- Team repository: `RoboticsClubatUCF/Project-STORM`, team branch `tt/navigation-refactor`
- Arm: `src/storm_arm` on team branch `sv/robotic-arm` (3 joints, one commit on top of the navigation branch). `devsamuelv/ros-jazzy-moveit2` is the separate SO-101 version, for reference
- Assigned to me: the Nav2 navigation issue and the MoveIt 2 arm integration
- Started Tuesday December 15, 2026. Re-planned on December 20 after December 15 to 19 were lost, then the same day to 8 Storm hours a week inside the 4-hour daily window (`OPERATING_PLAN.md`). UCF spring classes start Monday January 11, 2027
- Order: Phase 1 Nav2, then Phase 2 rover and arm. At 8 hours a week Phase 1 lands between January 13 and 20, both phases between February 10 and 24 (Budget). Proof every Friday: evidence table and one status line
- Goal (Mark 0, simulation only): the rover drives to a goal, stops, and the arm moves to a preset pose
- DAgger is off my plan unless the team assigns it (moved to Later)

## Rules
- I write the diagnostic tests (in `devscripts/personal/`) and the fix, on my own branch.
- No pushes, merges or pull requests to the team repository unless I say so.
- Evidence means a repeatable command and its output, a screenshot, a log line or a measured number.
- I work only on what I am assigned. Extra work happens only when I am tasked with it.
- If I finish early, I report what is done with its numbers and ask for the next task.
- Anything that does not work, or that I cannot explain, stays out.

## Budget (estimates)

| Work | Storm hours needed |
|---|---|
| Phase 1: Nav2 fixes | 27 to 33 |
| Phase 2: rover and arm Mark 0 | 33 to 42 |
| Total | 60 to 75 |

Storm gets 8 hours a week: two 4-hour windows, Wednesday and Friday (Wednesday and Thursday in the weeks of December 25 and January 1), from December 23. The 16 Storm labs run in lab windows, not in Storm hours.

| Storm window | Date | Storm hours so far |
|---|---|---|
| 1 | Wed Dec 23 | 4 |
| 2 | Thu Dec 24 | 8 |
| 3 | Wed Dec 30 | 12 |
| 4 | Thu Dec 31 | 16 |
| 5 | Wed Jan 6 | 20 |
| 6 | Fri Jan 8 | 24 |
| 7 | Wed Jan 13 | 28 |
| 8 | Fri Jan 15 | 32 |
| 9 | Wed Jan 20 | 36 |
| 15 | Wed Feb 10 | 60 |
| 19 | Wed Feb 24 | 76 |

- Phase 1 is done between window 7 (January 13) and window 9 (January 20); both phases between window 15 (February 10) and window 19 (February 24), with no missed windows.
- January 18 cannot be reached at 8 hours a week.
- If Storm drops to 4 hours a week after Phase 1 (a class-season lever in `OPERATING_PLAN.md`), Phase 2 ends between mid-March and early April.
- Debugging time is the least predictable part.

## Storm window (the full week is in OPERATING_PLAN.md)

| Time (default) | Step | Minutes |
|---|---|---|
| 8:00 to 8:10 | Reread the Storm log; write today's question, prediction and first command | 10 |
| 8:10 to 10:10 | Deep block A: runs against today's question | 120 |
| 10:10 to 10:30 | Break | 20 |
| 10:30 to 12:20 | Deep block B: test, fix, measure, test tooling | 110 |
| 12:20 to 12:30 | Shutdown: evidence table, one-line status, next window's first command, one interview question | 10 |

The Friday window (Thursday in holiday weeks) ends with the weekly proof: the evidence table and one status line to the team.

## Storm labs
What to read for each lab (RoboCloud Hub lessons, articles and browser labs, then official documentation, book chapters and papers): [RESOURCES.md](../../RESOURCES.md). Skip any lab I have already scored and pull the next one forward.

| Date | Labs | Phase |
|---|---|---|
| Sun Dec 20 | ROS01 Nodes, topics and discovery; ROS02 Services and parameters; ROS04 Actions and launch files | 1 |
| Mon Dec 21 | ROS03 Quality of service; ROS09 rosbag2; E01 Transforms and quaternions | 1 |
| Tue Dec 22 | P01 Kinematics and Jacobians; P02 Configuration space and A*; ROS11 Inside Nav2 | 1 |
| Mon Dec 28 | ROS05 tf2 transform tree; ROS06 Lifecycle nodes; P14 Statistics for robot evaluation | 1 |
| Tue Dec 29 | P03 Sampling-based planning; ROS08 ros2_control; ROS12 Inside MoveIt 2 | 2 |
| Mon Jan 4 | RS06 State machines and safe stopping | 2 |

- 9 of the 12 Phase 1 labs are done before Storm window 1; ROS05, ROS06 and P14 land before window 3.
- P14 and RS06 list P05 and RS04 as prerequisites, but neither notebook uses them, so they run early.
- Every other lab: the calendar in `OPERATING_PLAN.md`.

## Phase 1 setup knowledge
From the team's `docs/TESTING.md`, the launch files on `tt/navigation-refactor` (unchanged since November 26) and my December 9 recap.

### One-time setup
Open the repository in VS Code and reopen it in the devcontainer (`.devcontainer/intel` or `.devcontainer/wsl`). Then, inside the container:

```bash
git config --global --add safe.directory /workspaces/Project-STORM
cd /workspaces/Project-STORM
git fetch origin
git switch -c <my-branch> origin/tt/navigation-refactor --no-track
mkdir -p devscripts/personal
```

If the commit history looks different inside the container, I am in a snapshot copy, not the bind mount.

### Build

```bash
cd /workspaces/Project-STORM
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src --rosdistro jazzy -r -y
colcon build --symlink-install 2>&1 | tee /tmp/build.log
source install/setup.bash
```

- Use plain colcon for simulation: `devscripts/build.sh` forces the CAN driver on (N-13).
- Every new terminal: `cd`, source ROS, source `install/setup.bash`.
- With `--symlink-install`, YAML, launch and Python edits need no rebuild; C++ edits do.
- Delete `build install log` only after a failed build. Run `colcon test` only after a successful build.

### Run one isolated, headless simulation

```bash
# Same two values in every terminal of one run
export ROS_DOMAIN_ID=54 GZ_PARTITION=storm_test
ros2 launch storm_bringup simulation.launch.py gui:=false rviz:=false
```

| Launch argument | Values (default first) | Use |
|---|---|---|
| `environment` | `arena`, `urc`, `urc_mission` | arena walls, or MDRS terrain with the URC profile |
| `truth_pose` | `false`, `true` | `true` swaps odometry for Gazebo's exact pose and pins map to odom; needs `mode:=slam` |
| `mode` | `slam`, `localization` | `localization` runs AMCL on the file given in `map:=` |
| `navigation` | `true`, `false` | `false` for manual driving only |
| `gui`, `rviz` | `true`, `false` | `false` for headless runs |
| `params_file` | empty | empty uses `nav2.yaml` (arena) or `nav2_urc.yaml` (URC); point it at an edited copy for one-variable tests |
| `map`, `world`, `spawn_z`, `headless_rendering` | | rarely needed |

`truth_pose:=true` fixes localization, not obstacle detection. If a problem persists with it on, look at perception or planning; if it disappears, look at localization.

### Check the stack is up

```bash
ros2 control list_controllers                                   # both controllers active
ros2 topic info /cmd_vel --verbose                              # one TwistStamped subscriber
timeout 10 ros2 topic echo /odom --once --field child_frame_id  # base_footprint
timeout 10 ros2 topic echo /scan --once --field header
timeout 10 ros2 run tf2_ros tf2_echo map base_footprint
ros2 lifecycle get /bt_navigator                                # active
ros2 lifecycle nodes                                            # then ros2 lifecycle get <node> for each (N-09)
```

If the navigator stays inactive, check the scan and odometry first, then the transform from map to base_footprint. If the command line sees no topics, check the sourced overlay and the domain in both terminals.

### Send one goal from the command line

```bash
ros2 action send_goal --feedback /navigate_to_pose nav2_msgs/action/NavigateToPose \
  '{pose: {header: {frame_id: map}, pose: {position: {x: 1.0, y: 0.0}, orientation: {w: 1.0}}}}'
```

In AMCL mode, set the initial pose first:

```bash
ros2 topic pub --once /initialpose geometry_msgs/msg/PoseWithCovarianceStamped \
  '{header: {frame_id: map}, pose: {pose: {orientation: {w: 1.0}}}}'
```

In URC, the docs' tested goal is (-1.0, 1.0) with orientation z 0.9238795, w 0.3826834. Keep goals inside the observed costmap: the URC global costmap is a 40 m rolling window.

### Read an abort

| Log line just before the result | Part that gave up |
|---|---|
| "Failed to create plan" | planner (NavFn) |
| "No valid trajectories" | controller (DWB) |
| "Failed to make progress" | progress checker: 0.2 m within 15 s |
| Recoveries, then abort | the line before the first recovery is the real cause |

Goals inside an obstacle or its 0.75 m inflation are expected to abort.

### Record evidence

```bash
mkdir -p ~/storm_runs
ros2 bag record -o ~/storm_runs/$(date +%Y%m%d-%H%M%S)-<label> \
  /tf /tf_static /clock /odom /simulation/ground_truth/odom /scan /cmd_vel /plan \
  /local_costmap/costmap /global_costmap/costmap /rosout
```

Replay with `ros2 bag play <folder> --clock`. Compare `/odom` against `/simulation/ground_truth/odom`, which is published in both pose modes.

### Run the smoke mission

```bash
ros2 run storm_mission mission \
  --mission "$(ros2 pkg prefix --share storm_mission)/missions/mdrs_smoke.json" \
  --max-leg 0.6 --allow-unobserved --execute --report /tmp/smoke-$(date +%H%M%S).json
```

Each run needs a new report filename. Leaving out `--execute` gives a preview.

### Clean up between runs

```bash
pkill -f "gz sim"; pkill -f rviz2; ros2 daemon stop
```

### Team tools to reuse instead of rebuilding

| Tool | What it gives me |
|---|---|
| `colcon test --packages-select storm_navigation` then `colcon test-result --verbose` | the existing settings checks (footprint, stamped commands, saved map) |
| `python3 devscripts/test_local_obstacles.py` | spawns a box, checks marked costmap cells and that commands stop; needs the dashboard backend running on the same domain (`docs/LOCAL_NAVIGATION.md`) |
| `python3 devscripts/test_headless_mission.py --output <new folder> --rate 4 --domain 78` | headless 1 km GNSS mission with logs and a status file; uses true pose (`docs/HEADLESS_VALIDATION.md`) |

### Values I'm reading against (`nav2.yaml`)
- Footprint 0.64 m long by 0.94 m wide; inflation radius 0.75 m; costmap resolution 0.05 m
- Planner NavFn; controller DWB at 0.3 m/s top speed with `min_vel_x: 0.0` (no reverse)
- Goal checker 0.2 m and 0.25 rad; progress checker 0.2 m within 15 s
- Obstacle layer `inf_is_valid: true`, `raytrace_max_range: 15.0`
- Lidar minimum range 1.0 m (Gazebo plugin and `scan.py`)
- Collision monitor runs only when the profile's YAML defines it (URC)

```text
Nav2 controller/behaviors -> cmd_vel_nav -> velocity_smoother -> cmd_vel -> diff_drive_controller        (arena)
                                                              -> cmd_vel_checked -> collision_monitor -> cmd_vel   (URC)
map --SLAM/AMCL--> odom --diff_drive--> base_footprint --robot_state_publisher--> base_link -> wheels, lidar_link
```

### Concepts this problem needs

| Concept | Why the Nav2 problem needs it | Learn it in |
|---|---|---|
| ROS 2 graph, domains and discovery | isolating runs and finding topics | ROS01 |
| Parameters | reading and changing Nav2 settings (`ros2 param get`) | ROS02 |
| Quality of service | sensor topics that silently fail to connect | ROS03 |
| Actions and launch arguments | sending NavigateToPose goals; the launch switches above | ROS04 |
| Recording and replay | evidence I can rerun | ROS09 |
| Frames: map, odom, base_footprint | what `truth_pose` changes; localization versus perception | E01, ROS05 |
| Configuration space and graph search | what inflation means; how NavFn plans | P01, P02 |
| Costmap inflation and trajectory scoring | why goals abort; how DWB picks a command | ROS11 |
| Obstacle layer marking and clearing | how obstacles enter and leave the costmap | Nav2 docs: Obstacle Layer |
| Lifecycle nodes and the lifecycle manager | N-09 | ROS06 |
| Behavior tree navigator and recoveries | what happens between goal and abort | Nav2 docs: BT Navigator, Behavior Server |
| Simulation time | every node on `/clock`; bags replayed with `--clock` | ROS 2 docs: About time |
| Success-rate intervals and trial counts | before and after claims | P14 |

### Read before the first run
- Team: `README.md`, `docs/ARCHITECTURE.md`, `docs/TESTING.md`, `docs/LOCAL_NAVIGATION.md`, `docs/validation/2026-11-09-waypoint-diagnosis.md`
- Nav2 docs (Jazzy): Costmap 2D, Obstacle Layer, Inflation Layer, Controller Server, DWB, BT Navigator, Behavior Server, Lifecycle Manager, Collision Monitor
- Files: `src/storm_navigation/config/nav2.yaml` and `nav2_urc.yaml`, `src/storm_navigation/launch/navigation.launch.py`, `src/storm_bringup/launch/simulation.launch.py`

## Testing approach
- Script the reproduction first: fixed world, fixed goal, fixed seed, one command.
- Change one variable per run, such as `truth_pose` on versus off.
- Write the prediction before every run; log predicted versus observed.
- Every confirmed bug becomes a regression test that fails before the fix and passes after.
- Three levels: plain pytest for logic and parameter values, `launch_testing` for nodes coming up active (N-09), full simulation runs for goal success.
- Run headless in batches and record with rosbag2; replay recordings to study a failure; open the GUI only to look at one failure.
- Enough trials to make a claim: 10 or more runs per condition for before and after (P14 sets the count).

## Phase 1 (Storm windows 1 to 9, from December 23): fix the main Nav2 issues
Storm labs (done by December 28): ROS01, ROS02, ROS03, ROS09, ROS04, E01, ROS05, P01, P02, ROS11, ROS06, P14
- [ ] Make my own branch from the team branch and open the Jazzy devcontainer (one-time setup above)
- [ ] Reread the assigned issue; write expected versus observed behavior
- [ ] Reproduce in Gazebo Harmonic with one fixed goal, at least 2 of 3 tries
- [ ] List candidate causes and what a test for each should check
- [ ] Write and run my tests, with `truth_pose` on and off
- [ ] Checkpoint (end of Storm window 4, Thursday December 31): one cause named, or ask the captain or teammate for review that day
- [ ] Make the smallest fix on my branch and keep the test as a regression test
- [ ] Build the regression run on Storm (sprint lab S16): fixed goal set, one command
- [ ] Record before and after on the fixed goal set: success rate, time to goal, collisions
- [ ] Check N-09 and N-10
- [ ] Send the summary to the captain

## Team communication
- [ ] Every Friday Storm window (Thursday in holiday weeks): evidence table and one status line
- [ ] Tell the captain the projected dates at 8 hours a week: Phase 1 by January 20 at the latest, Mark 0 by February 24 at the latest
- [ ] Before December 28: tell my teammate DAgger is off my plan unless they assign it
- [ ] When Phase 1 is done: summary with numbers to the captain
- [ ] When Phase 2 is done: demo clip and known problems to the captain, then ask for the next task

## Phase 2 setup knowledge
From `src/storm_arm` on `sv/robotic-arm`.

```bash
# On my own branch only
git fetch origin
git merge origin/sv/robotic-arm
```

- The arm branch adds `ros-jazzy-moveit` and `ros-jazzy-ros2-control` to the devcontainer image, so rebuild the container once.
- Run the arm alone with `ros2 launch storm_arm demo.launch.py`; add `launch_rviz:=false` for a headless check.
- Planning group `arm`, end effector `tool0`, named poses `home` and `folded`, joints `base_yaw_joint`, `shoulder_pitch_joint`, `elbow_pitch_joint`. The 3-joint KDL solver cannot reach arbitrary 6D poses.
- What the checklist changes: the URDF fixes the arm to `world`, has no `<inertial>` tags, and runs `FakeArmSystem` mock hardware under its own `ros2_control_node` at `/controller_manager`, while Gazebo's `gz_ros2_control` has to be the only controller manager. `demo.launch.py` defaults `use_sim_time` to false.
- Concepts and labs: fixed joints and frames (ROS05), ros2_control in Gazebo (ROS08), planning scene and OMPL (ROS12, P03), inverse kinematics limits (P01), the interlock as a state machine (RS06).
- Docs: MoveIt 2 tutorials (Jazzy), gz_ros2_control, ros2_control controller manager.

## Phase 2 (after Phase 1, about Storm windows 8 to 19): rover and arm
Storm labs (done by January 4): P03, ROS08, ROS12, RS06
- [ ] Bring `src/storm_arm` into my branch; its own demo launches and plans
- [ ] Confirm with the captain that this 3-joint arm is the one to use
- [ ] Mount the arm on the rover model and check the transform tree
- [ ] Give the arm links mass and inertia (none are defined now)
- [ ] Run the arm in Gazebo instead of mock hardware, under one controller manager
- [ ] Point MoveIt at the combined model; the arm does not plan through the rover body
- [ ] Sequence by hand (about halfway through Phase 2): drive, stop, arm to preset pose
- [ ] One launch command and one script run the whole sequence
- [ ] Arm stays folded while driving; no drive commands while the arm moves
- [ ] At least 8 of 10 runs succeed
- [ ] Write down known problems, record a demo clip and send it to the captain (end of Phase 2)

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

Phase 1 covers N-09 and N-10. Later batch order: N-13, then N-05 to N-07, then N-01 to N-03, then N-08 and N-04.

Obstacle table columns: obstacle, height, on map, on costmap, goal distance, result, time, log line before result.

## Later (not in this window)

### DAgger training pipeline (only if assigned)
Matched labs: P05 and P07, already in the lab plan (December 30 and January 5). Nav2 is the teacher, so it has to work first: the student copies its mistakes.
- [ ] Check whether Storm already has a teacher and student loop
- [ ] Decide what the student drives (suggested: only the final approach)
- [ ] Run simulations headless from one script with fixed seeds, split into training and held-out maps (reuse the Phase 1 regression run)
- [ ] Time one run and set the number of runs per round from that
- [ ] Record the Nav2 baseline: success rate, time to goal, path length, collisions
- [ ] Put the student behind `collision_monitor` (see N-10)
- [ ] Log observation and command pairs from Nav2, then train a behavior cloning student
- [ ] DAgger rounds 1 to 3: student drives, Nav2 labels, retrain, score
- [ ] Compare behavior cloning, DAgger and Nav2 on the held-out maps

### Other later work
- [ ] Stretch, only after 8 of 10 and only if assigned: camera sees a target and the arm points at it
- [ ] Fuller metrics: recoveries, position and heading error, localization error
- [ ] Remaining findings N-01 to N-08 and N-11 to N-15
- [ ] Compare DWB, MPPI and the learned policy on the same seeds, with domain randomization
- [ ] Next version: try Action Chunking with Transformers and Diffusion Policy against the DAgger student on the same seeds (Diffusion Policy needs lead approval)
- [ ] Deploy behind an off-by-default flag, shadow mode first, then staged real-robot rollout
- [ ] N-16 full mission sequencer (Phase 2 only builds a simple script)
- [ ] N-18 `twist_mux`
- [ ] N-19 Jetson compute budget
- [ ] Consider: GPS. `storm_mission` already plans GNSS waypoint missions (`docs/GNSS_WAYPOINTS.md`) but uses the simulator's true pose; fusing GNSS with the inertial measurement unit builds on N-07. Ask the captain who owns it first
