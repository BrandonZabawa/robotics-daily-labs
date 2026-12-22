# Class projects, Spring 2027

Three projects, one per class, in 3 months: Monday January 11 to Sunday April 11, 2027. That is 12 working weeks plus spring break (March 15 to 21). Each project gets one 4-hour window a week, 48 hours in all. Project Storm is not counted here. Updated December 21, 2026.

- **Weeks:** 1 to 9 run January 11 to March 14, and 10 to 12 run March 22 to April 11.
- **In this file:** what each project is for, what fits in the 3 months, the skills it teaches week by week, and how much of the prep sheet it covers.
- **Not in this file yet:** the end-to-end deliverables. I write those next, in 2 days to 1 week. The targets below are drafts to start from; most come from December 10 and 20.
- **Same skill list as a spreadsheet:** `curriculum/project_skills.csv`. After changing it, run `python tools/coverage.py`. That rewrites the skill lists, the coverage numbers and the lab order here.

## 1. FG AI-Coach (CAP 6412, Thursday window)

**Overall objective:** an AI coach that watches fighting game matches from video alone, finds a player's habits, explains them in words tied to the moment they happened, and works across games without overfitting to one.

**Objectives for the 3 months** (recorded matches, Street Fighter 6 first)
- Read the match from video: health, timer and both characters. Target: 95% correct on 200 held-out frames.
- Recognize hits, blocks and whiffs, and beat a rules-only baseline. Target: F1 score of 0.8 on a match it never saw.
- Turn events into habits and a report with timestamps. Target: I confirm 8 of 10 flagged mistakes.
- Hold up on a second game. Target: accuracy drops by less than 10 points.
- Run outside the notebook, exported and timed.

**Waits until after April 11:** the robot that watches the screen and presses the buttons, live capture, adapting to a player in real time, plans aimed at a target rank.

**Cut first if behind:** the export, then the second game.

**Class facts:** approved by the professor, including solo work. 20% of the grade is homework mini quizzes. The approved idea includes the robot, so confirm in week 1 that software first is fine.

**Skills by week**

<!-- skills coach: tools/coverage.py writes this -->
- **Weeks 1 to 2 (8 hours): Turn recorded matches into data**
  - Labs first: P07, RS01
  - Dataset labeling and leak-free splits (not on the sheet): Label frames from recorded matches; whole matches stay on one side of the split
  - Validation split and early stopping: Hold out full matches and stop training on their error
  - Reading on-screen bars and text (not on the sheet): Read health bars and the round timer; count wrong reads on held-out frames
  - Test doubles and coverage: Test the game adapter on fake frames and report test coverage
- **Weeks 3 to 4 (8 hours): Find and follow both characters**
  - Labs first: P08, E03, E07
  - Convolution: The filters inside the character detector; check one layer by hand
  - Backpropagation and gradient descent: Train the detector and read its loss curves
  - Convolutional networks: The detector itself, measured on held-out matches
  - Fine-tuning a pretrained detector (YOLO) (not on the sheet): Start from a pretrained detector and compare it with training from scratch
  - Intersection over union and non-maximum suppression: Match predicted boxes to labels and drop duplicates
  - Average precision: The detector score on held-out matches
  - Kalman filter: Predict each character through overlaps and missed detections
  - Kalman gain: Log how far the filter trusts each detection
  - Process noise (Q) and measurement noise (R): Tune both on one match and report tracking error on another
  - Innovation: Reject detections that land too far from the prediction
  - Tracking two objects without swapping them (not on the sheet): Count identity swaps per match
- **Weeks 5 to 7 (12 hours): Recognize hits, blocks and whiffs over time**
  - Labs first: P09
  - Rules baseline and gradient boosted trees (not on the sheet): The simple versions the network has to beat
  - Attention and transformers: A small transformer reads a window of frames and names the event
  - Event detection with a frame tolerance (not on the sheet): An event counts only when it lands within a few frames of the label
  - Precision, recall and F1 score (not on the sheet): Scored per event type on a match it never saw
  - Paired policy comparison and trial counts: Network against baseline on the same clips
- **Weeks 8 to 9 (8 hours): Turn events into habits and advice**
  - Clustering and sequence statistics (not on the sheet): Group repeated situations to find habits, such as the same answer to the same threat
  - Probability calibration (not on the sheet): When the coach says 80 percent sure, it is right about 80 percent of the time
  - Language model text tied to evidence (not on the sheet): Every sentence of advice points to an event and a timestamp in the log
  - Confidence intervals for success rates: Report how sure each habit rate is, given how often it happened
- **Weeks 10 to 12 (12 hours): Second game, speed and report**
  - Labs first: X01, X02, X04
  - Domain shift and few-label adaptation (not on the sheet): Run the same pipeline on a second game and measure the drop
  - ONNX, TensorRT, TensorFlow Lite: Export the detector to ONNX and run it from C++
  - Quantization: Shrink the detector to 8-bit integers and measure the accuracy lost
  - Latency versus throughput: Milliseconds per frame against frames per second
  - Ablation study and failure analysis (not on the sheet): Remove one part at a time; sort the misses into causes
<!-- end skills coach -->

## 2. Super Mario 64 agent (EEL 6812, Monday window)

**Overall objective:** Mario plays like a robot. The agent sees only the screen, decides, and presses the controller, and every claim about it has a statistic behind it.

**Can it play the whole game in 3 months? No, so this is a near-pure AI project with a thin ROS 2 layer.**
- A normal finish needs 70 of the 120 stars. 48 hours is about 41 minutes per star.
- The most detailed open project found on December 21, [puff-rs-envs](https://github.com/bigmah/puff-rs-envs) (last updated November 28, 2026), works on one star at a time. Its README says no policy has taken its main star from the start of the level in one episode.
- The furthest public attempt found reached [13 stars and the first Bowser fight](https://www.youtube.com/watch?v=dpyycTh91X8) in its part 1 (November 24, 2026).
- ROS 2 works as the wrapper around the finished agent. Training stays outside it: without a screen the game runs at thousands of frames a second, and sending every frame through ROS 2 would slow that down.

**Objectives for the 3 months**
- Make the game repeatable: same inputs, same Mario, twice. Go or no-go by Sunday January 24.
- Reach 1 chosen star from the screen alone, then up to 3. Behavior cloning first, then DAgger (dataset aggregation). Target: 100 paired starts per version.
- Compare a convolutional network with a transformer that predicts several inputs at once.
- Visual SLAM: recover the camera's path from the frames alone and score it against the game's true camera path.
- Show it as robot software: a game node, an agent node and a recorded run in ROS 2.

**The teacher:** speedrun input files are good first demonstrations, but they cannot say what to do once Mario is off their path, and DAgger needs exactly that answer. So the teacher is a scripted route follower that reads Mario's true position from game memory. A short savestate search is the backup. Not checked yet: whether published speedrun files replay exactly in the game versions below. If they do not, my own recorded play is the first dataset.

**Ways to run the game** (checked December 21, 2026; all need a cartridge dump I made myself)
- [puff-rs-envs](https://github.com/bigmah/puff-rs-envs): the real cartridge recompiled for the computer. Repeatable to the bit, save states, screen frames (these need Vulkan on Linux), Linux and macOS only. It has no license file, so run it as an outside program and do not copy its code into a GPL repository.
- [sm64-binds](https://pypi.org/project/sm64-binds/): Python, MIT license. Gives positions, stars and camera position, and can copy a running game. Its documentation shows no screen output, so it is only a quick way to try out the teacher.

**Waits until after April 11:** the whole game, reinforcement learning on top of the student, a world model of the game.

**Cut first if behind:** stars 2 and 3, then the transformer.

**Class facts:** the prerequisite is EEL 5825, EEL 4798, EEL 4750 or consent of the instructor, so check that the override is on file. Ask in week 1 whether a game project and solo work are allowed.

**Skills by week**

<!-- skills mario: tools/coverage.py writes this -->
- **Weeks 1 to 2 (8 hours): Make the game a repeatable test bench**
  - Deterministic simulation and replay tests (not on the sheet): Replay the same inputs twice and get the same Mario; go or no-go
  - Connecting C++ and Python to a running game (not on the sheet): Step the game, read its state and copy its frames out
  - Demonstration logging (not on the sheet): Frame, game state and controller input saved for every step
- **Weeks 3 to 5 (12 hours): Copy a teacher from pixels**
  - Labs first: P07, E07
  - Teacher and student learning (not on the sheet): The teacher reads the true position from game memory; the student sees only the screen
  - Behavior cloning: Predict the controller input from the screen
  - Convolution: The filters that read the game screen
  - Convolutional networks: The screen encoder of the student
  - Backpropagation and gradient descent: Train the student and watch for overfitting
  - Validation split and early stopping: Hold out whole demonstrations, not random frames
  - Confidence intervals for success rates: Star rate over 100 starts with its interval
- **Weeks 6 to 7 (8 hours): Fix the drift**
  - Compounding error (not on the sheet): Plot distance from the route against time for the cloned student
  - DAgger (dataset aggregation) (not on the sheet): The teacher labels the states the student wanders into; retrain; repeat
  - Paired policy comparison and trial counts: Before and after DAgger on the same 100 starts
- **Week 8 (4 hours): Try a transformer**
  - Labs first: P09
  - Attention and transformers: The student looks at a history of frames
  - Action chunking transformer, diffusion policy: Predict several inputs at once instead of one
  - Ablation study and failure analysis (not on the sheet): Frame history and chunk length changed one at a time
- **Weeks 9 to 11 (12 hours): Work out where the camera is (Visual SLAM)**
  - Labs first: E06, E08, E09
  - Pinhole camera model: The game's field of view gives the focal length
  - Intrinsics and extrinsics: Camera matrix from the game settings, camera pose from the frames
  - Optical flow: Follow points from frame to frame
  - Feature matching and two-view geometry (not on the sheet): Camera motion from matched points, up to an unknown scale
  - Perspective-n-Point: Camera pose from points already on the map
  - Reprojection error: The number that says whether the pose is right
  - Homogeneous transform: Chain camera poses into one path
  - Quaternion and Euler angles: Compare estimated and true camera rotation
  - Simultaneous localization and mapping: Build the map and the path together
  - Loop closure: Run a lap of a level and remove the drift when the start is seen again
  - Trajectory error (not on the sheet): Estimated path against the game's true camera path
- **Week 12 (4 hours): Thin ROS 2 layer and final runs**
  - Labs first: ROS07
  - ROS 2 nodes and topics: One node runs the game, one runs the student
  - Custom interfaces (msg and srv): A message for the game state
  - ROS 2 quality of service: Frames may drop, controller inputs may not
  - ROS 2 launch files: One command starts the demo
  - rosbag2 recording and analysis: Record a run and measure the delay from screen to input
<!-- end skills mario -->

## 3. Mobile Gambit (CAP 5610, Tuesday window)

**Overall objective:** a rover with an arm that drives to a chessboard, reads it, and picks up and places pieces on the right square without breaking a rule of chess. Playing at 500 Elo is the floor and 1700 is the ceiling. Teaching by doing comes last.

**Objectives for the 3 months** (all in Gazebo simulation)
- Read the board and allow only legal moves. Target: 98% of squares. Fall result to beat: 93.5% of squares, and 94 of 95 moves detected, in simulation.
- Learn to grasp: a network picks a side or top approach from the depth camera and beats two baselines. Target: 40 of 50 grasps. This is the part the class grades.
- Place on the right square without touching the neighbors. Target: a success rate over 50 trials.
- Drive up, stop, find the board again, and check arrival before the arm moves. Target: a success rate over 20 runs.
- Play legally. Target: no illegal move in 100 games, and 20 wins out of 20 against a random mover. That second number stands in for 500 Elo, because Stockfish's strength setting stops at 1320.

**Waits until after April 11:** the real SO-ARM101, strength above the floor, teaching, learned pick and place from demonstrations, visual servoing.

**Cut first if behind:** the driving. The rover starts parked at the board.

**Class facts:** confirm in week 1 that a robotics project meets the class rubric. The fall board reader came from CAP 5415, so get permission before reusing it here.

**Skills by week**

<!-- skills gambit: tools/coverage.py writes this -->
- **Weeks 1 to 2 (8 hours): Put the rover and arm in simulation**
  - Labs first: ROS07
  - URDF and robot_state_publisher: One model of the rover, the arm and the camera mast
  - tf2 transform tree: Every frame from map to gripper
  - Homogeneous transform: Board square to gripper pose
  - Quaternion and Euler angles: Gripper orientation for side and top approaches
  - ROS 2 services and parameters: Tune without rebuilding
  - ROS 2 launch files: One command starts the simulation
  - rclcpp node built with colcon: The arm and game nodes in C++
  - Continuous integration (not on the sheet): Build and test on every push
- **Weeks 3 to 4 (8 hours): Read the board**
  - Labs first: P06, E06, E07
  - Pinhole camera model: Board squares to pixels and back
  - Intrinsics and extrinsics: Calibrate the mast camera
  - Reprojection error: Calibration quality in pixels
  - Perspective-n-Point: Board pose from its corner markers
  - Homography: Flatten the board into 64 squares
  - Sim-to-real gap and domain randomization: Random light and piece colors in training, tested on looks it never saw
  - Chess rules as a filter (not on the sheet): Reject any reading or move that is not legal
- **Weeks 5 to 7 (12 hours): Learn to grasp a piece (the graded part)**
  - Labs first: P07, E10
  - Voxel downsampling of point clouds: Thin the depth camera cloud
  - RANSAC plane fitting: Remove the board surface
  - Euclidean clustering: Separate one piece from its neighbors
  - Grasp sampling and labeling (not on the sheet): Try grasps in simulation and record which ones hold
  - Hand-written and gradient boosted tree baselines (not on the sheet): The two versions the network has to beat
  - Convolutional networks: Score each side or top grasp
  - Backpropagation and gradient descent: Train the grasp network
  - Validation split and early stopping: Hold out whole piece types
  - Paired policy comparison and trial counts: Network against both baselines on the same boards
  - Confidence intervals for success rates: 50 grasps with an interval, not only a percentage
- **Weeks 8 to 9 (8 hours): Pick up and place properly**
  - Forward and inverse kinematics: Reach all 64 squares
  - Jacobian and singularities: Measure how close each square puts the arm to a singular pose
  - Singularity: Reject poses the arm cannot hold
  - Configuration space: Plan in joint angles
  - A*, RRT, probabilistic roadmap: Compare two arm planners on time and success
  - Planning scene and collision checking: Neighboring pieces are obstacles
  - Trajectory time scaling: Slow down near other pieces
  - Joint trajectory time parameterization: Velocity and acceleration limits checked on every path
  - ROS 2 actions: Pick and place as a goal with feedback and cancel
- **Weeks 10 to 11 (8 hours): Drive up to the board**
  - Labs first: E08, E04, E05, RS07
  - Occupancy grid: The map of the room
  - Configuration space and A* search: The route to the board
  - Costmap inflation: How close the rover may stop to the table
  - Local trajectory rollout and scoring: Tune the final approach
  - Particle filter: Where the rover is on the map; position error on arrival
  - Extended Kalman filter: Fuse wheel and motion sensor data; drift with and without it
  - Jacobian: The matrices inside that filter
  - Lifecycle (managed) nodes: Navigation comes up in a known order
  - Behavior tree: Drive, check arrival, read, pick, check, place, retry
- **Week 12 (4 hours): Full runs and report**
  - ROS 2 nodes and topics: The whole system running together
  - rosbag2 recording and analysis: Every counted run is recorded
  - Engine strength testing (not on the sheet): Legal play over 100 games, then wins against a random mover
  - Ablation study and failure analysis (not on the sheet): Sort every failed run into a cause
<!-- end skills gambit -->

## Coverage of the prep sheet

How it is counted:
- A project skill counts when I set it up, run it and measure a result. A lab skill counts when the lab is scored. Until then every number here is a plan.
- AI means the sheet's estimation, perception, planning, learning and deployment skills. Middle layer means ROS 2, control, and the two selection maps. Embedded is the rest.
- The goal is 72% to 98%.

<!-- coverage: tools/coverage.py writes this -->
- **All 78 labs and the 3 projects:** 77% of the whole sheet (201 of 260)
  - AI 96% (68 of 71); Middle layer 95% (36 of 38); Embedded 64% (97 of 151)
- **Only the 43 labs the projects lean on, and the 3 projects:** 39% of the whole sheet (102 of 260)
  - AI 79% (56 of 71); Middle layer 66% (25 of 38); Embedded 14% (21 of 151)
- **Labs stop at the 24 planned by January 8, and the 3 projects:** 33% of the whole sheet (86 of 260)
  - AI 62% (44 of 71); Middle layer 66% (25 of 38); Embedded 11% (17 of 151)
- **The 3 projects alone, no labs:** 23% of the whole sheet (60 of 260)
  - AI 61% (43 of 71); Middle layer 37% (14 of 38); Embedded 2% (3 of 151)
- **FG AI-Coach by itself:** 17 sheet skills (16 AI, 0 middle layer, 1 embedded), plus 12 that are not on the sheet
- **Super Mario 64 agent by itself:** 23 sheet skills (18 AI, 4 middle layer, 1 embedded), plus 9 that are not on the sheet
- **Mobile Gambit by itself:** 41 sheet skills (27 AI, 13 middle layer, 1 embedded), plus 6 that are not on the sheet
- **AI and middle layer skills nothing covers:** Two-way time transfer; Warp, block, coalescing; Systolic array; Bus selection map; Compute selection map
<!-- end coverage -->

What the numbers say:
- The labs carry the coverage. The projects prove it: a recruiter can see a project skill working.
- The labs that finish after January 8 decide the result. Compare the first and third lines.
- Embedded is low on purpose: every missing skill belongs to a lab cut on December 9 (`PLAN.md`). Bringing back R06 (Yocto II) and R07 (multicore Linux), about 3 hours together, would lift embedded to 72% and the whole sheet to 82%.
- The AI figure is out of the AI skills on this sheet, not all of robotics AI. The wider project sheet from December 8 lists 70 AI topics, and by a rough count this plan covers a little under half of them. The biggest gaps there: image segmentation, vision transformers, vision-language models on camera frames, 3D reconstruction and hyperparameter search.

## Lab order that fits the projects

This needs the Wednesday and Friday windows. `OPERATING_PLAN.md` gives those to Project Storm, and then labs stop on January 8. Choose at the January 17 review.

<!-- labs: tools/coverage.py writes this -->
- **Done by January 8** (24 labs, dates in `OPERATING_PLAN.md`): ROS01, ROS02, ROS04, ROS03, ROS09, E01, P01, P02, ROS11, ROS05, ROS06, P14, P03, ROS08, ROS12, RS06, C01, C02, M02, M03, M04, P04, P05, E02
- **Next, in the order the projects need them** (19 labs, about 27 hours, done by February 7 at 8 hours a week): P07, ROS07, C04, RS01, P06, P08, E03, E06, E07, P09, E10, E08, E09, E04, E05, RS07, X01, X02, X04
- **Then the rest** (35 labs, all 78 done by March 28): P17, P15, P10, P11, P16, P12, P13, E11, E12, ROS10, D01, R01, D02, C03, M01, D03, R02, RS03, D04, RS04, C05, D06, C06, D07, C07, R03, R04, D08, C08, D12, M07, R05, H02, M05, M06
<!-- end labs -->

## What these projects replace in this repository

A real project replaces any capstone or sprint lab that covers the same material, once its number meets that folder's Done when line. No repeats.

- **Mobile Gambit** replaces CAP01 (ROS 2 workspace), CAP02 (navigation, 20 runs), CAP03 (vision-guided pick and place, 50 trials) and S04 (point cloud pipeline, if the baseline is written in C++).
- **Super Mario 64 agent** teaches the method behind CAP05 (imitation learning), but on a game. CAP05 still needs the real arm.
- **Still open:** CAP04 (real gripper), CAP06 (world model), S07 (real camera and board), and the imitation learning half of CAP07 (arm and rover).

## Time

- The full versions drafted in December add up to about 448 hours: 175 for the coach, 213 for Gambit, 60 for Mario. Three windows a week for 12 weeks is 144 hours. The objectives above are cut to fit, and the hours per stage are estimates.
- The December 16 goal of finishing by the halfway point (early March) would take 6 hours a week per project instead of 4.
- Checkpoint on Sunday February 7: every project has its first measured number, or its "cut first" item goes.
- Gambit is the tightest. The grasp network alone was drafted at 70 hours.

## Rules for all three

- Each class gets its own question and its own deliverables. Reusing one project, or its results, in two classes needs both instructors' permission in writing. Ask before building on shared code too.
- One evaluation harness for every project, built once: fixed seeds, paired comparisons, Wilson intervals and McNemar's test (lab P14), one log format.
- About 32 hours per project by early March, 48 by April 11 and 60 by late April. Anything past 48 is a stretch goal.
- After spring: the Georgia Tech online master's from fall 2027 if admitted; otherwise the UCF plan continues.

## If the Mario game test fails

First try another game whose emulator replays exactly. If that also fails, switch EEL 6812 to idea C by January 24 and keep the same weeks: a simulated arm (SO-ARM101 or UR) in MuJoCo learns pick and place from a scripted expert, with behavior cloning first, then DAgger, then a transformer with action chunking, compared on the same seeds. Start from 500 scripted demonstrations. Watch the overlap with Mobile Gambit.

Scores from December 20, from 1 to 5, higher is better. Risk is scored as safety (5 means low risk). Notes on the other ideas are in this file's history (commit 1c12962).

| Idea | Course fit | Reuse | Fits about 60 hours | Robotics portfolio | Risk | Total |
|---|---|---|---|---|---|---|
| C. Arm behavior cloning, DAgger and action chunking in MuJoCo | 4 | 5 | 4 | 5 | 4 | 22 |
| A. Super Mario 64 agent, emulator as a ROS 2 node (chosen) | 5 | 4 | 3 | 4 | 3 | 19 |
| F. Quantized network on a microcontroller | 4 | 3 | 4 | 4 | 4 | 19 |
| E. Action-conditioned world model of a game | 5 | 3 | 3 | 4 | 3 | 18 |
| D. Teacher-student blind quadruped | 4 | 4 | 2 | 5 | 2 | 17 |
| B. Learned value network to guide speedrun input search | 4 | 3 | 3 | 3 | 3 | 16 |
