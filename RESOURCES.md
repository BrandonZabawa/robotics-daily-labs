# Lab resources: what to read and try for each lab

For every lab in the operating plan (`OPERATING_PLAN.md`): the 24 labs dated December 20 to January 7, then the next 27 in order. RoboCloud Hub first, then official documentation, the books I own, and papers. Every link was opened or found on December 20, 2026.

The same list as a spreadsheet: `resources/lab_resources.csv`, one row per resource (lab, plan date, kind, title, link, when to read it). It opens in Google Sheets (File, Import) or Excel.

## How to use it
- Before a lab: read the first RoboCloud lesson listed (10 to 15 minutes), then close everything for the cold attempt, as the daily routine in README.md says.
- After scoring: work through the rest of the list for whatever the score says I missed. Other holds the official documentation, book sections and papers.
- Storm labs: the Storm line says where the lab shows up in the team repository. It points at what to understand; it does not solve the assigned work.
- Weekends: the quiz and flashcards for the week's topics, then the interview bank (`OPERATING_PLAN.md`, interview prep).

## Always open
- RoboCloud Hub: [Interview prep](https://www.robocloudhub.tech/interview), [Flashcards](https://www.robocloudhub.tech/flashcards), [Robotics quiz](https://www.robocloudhub.tech/quiz), [Mock exam](https://www.robocloudhub.tech/mock-exam), [All browser labs](https://www.robocloudhub.tech/urdf/labs), [Roadmap](https://www.robocloudhub.tech/roadmap)
- Interview articles: [28 ROS 2 Interview Questions and Answers (2026)](https://www.robocloudhub.tech/learn/blog/ros2-interview-questions-2026); [Top 25 Robotics Software Engineer Interview Questions (2026)](https://www.robocloudhub.tech/learn/blog/robotics-interview-questions)
- Runnable reference code: [PythonRobotics: sample code for many robotics algorithms (GitHub)](https://github.com/AtsushiSakai/PythonRobotics); [Modern Robotics code library (GitHub)](https://github.com/NxRLab/ModernRobotics)
- Books I own: Modern Robotics (Lynch and Park) (with the [Modern Robotics specialization (Coursera)](https://www.coursera.org/specializations/modernrobotics)), Robotics, Vision and Control, 2nd edition (Corke), Computer Vision: A Modern Approach, 2nd edition (Forsyth and Ponce), Deep Learning (Goodfellow, Bengio, Courville), Reinforcement Learning: An Introduction, 2nd edition (Sutton and Barto).

## Sunday December 20

### ROS01: ROS 2 nodes, topics and discovery (60 minutes, Storm Phase 1 lab)
Concepts: ROS 2 nodes and topics; DDS discovery and domain ID.

RoboCloud Hub
- [ROS 2 Fundamentals, lesson 1: The ROS 2 Philosophy: Nodes & Topics](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/the-ros-2-philosophy-nodes-topics)
- [ROS 2 Fundamentals, lesson 9: DDS Tuning](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/dds-tuning)
- [ROS 2 Fundamentals, lesson 14: ROS 2 Keywords Explained](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/ros-2-keywords-explained)
- [ROS 2 Beginners Guide: Install, Nodes, Topics & First Publisher](https://www.robocloudhub.tech/learn/blog/ros2-beginners-guide)
- [ROS 2 DDS Networking: Discovery, QoS Profiles & Multi-Robot Fleets](https://www.robocloudhub.tech/learn/blog/ros2-dds-networking)
- [Choosing a ROS 2 Middleware: Fast DDS vs Cyclone DDS vs Zenoh, and Fixing Discovery in Docker and WSL2](https://www.robocloudhub.tech/learn/blog/choosing-ros2-middleware-fast-dds-cyclone-dds-zenoh)
- Browser lab: [ROS 2 Workspace Lab](https://www.robocloudhub.tech/urdf/ide)

Other
- [ROS 2 Jazzy docs: Understanding nodes](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Nodes/Understanding-ROS2-Nodes.html)
- [ROS 2 Jazzy docs: Understanding topics](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Topics/Understanding-ROS2-Topics.html)
- [ROS 2 Jazzy docs: Discovery](https://docs.ros.org/en/jazzy/Concepts/Basic/About-Discovery.html)
- [ROS 2 Jazzy docs: The ROS_DOMAIN_ID](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Domain-ID.html)

Storm: The isolated headless run sets `ROS_DOMAIN_ID=54` and `GZ_PARTITION=storm_test`. After this lab, explain in one sentence why two simulations on one network stop seeing each other.

### ROS02: ROS 2 services and parameters (55 minutes, Storm Phase 1 lab)
Concepts: ROS 2 services and parameters.

RoboCloud Hub
- [ROS 2 Fundamentals, lesson 2: Services & Actions: Beyond Pub/Sub](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/services-actions-beyond-pub-sub)
- [ROS 2 Fundamentals, lesson 3: Parameters & Reconfiguration](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/parameters-reconfiguration)
- [ROS 2 Services and Service Types: What a Real Pick-and-Place Stack Actually Uses](https://www.robocloudhub.tech/learn/blog/ros2-services-service-types)
- Browser lab: [ROS 2 Workspace Lab](https://www.robocloudhub.tech/urdf/ide)

Other
- [ROS 2 Jazzy docs: Understanding services](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Services/Understanding-ROS2-Services.html)
- [ROS 2 Jazzy docs: Understanding parameters](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Parameters/Understanding-ROS2-Parameters.html)
- [ROS 2 Jazzy docs: Using the ros2 param command-line tool](https://docs.ros.org/en/jazzy/How-To-Guides/Using-ros2-param.html)

Storm: Every Nav2 value I will tune is a parameter. Dump the running controller server and costmap nodes with `ros2 param dump` and compare them with `nav2.yaml`.

### ROS04: ROS 2 actions and launch files (60 minutes, Storm Phase 1 lab)
Concepts: ROS 2 actions; ROS 2 launch files.

RoboCloud Hub
- [ROS 2 Fundamentals, lesson 2: Services & Actions: Beyond Pub/Sub](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/services-actions-beyond-pub-sub)
- [ROS 2 Fundamentals, lesson 5: Launch Files & URDF](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/launch-files-urdf)
- [ROS 2 Actions Deep Dive: Goal, Feedback, Result & Preemption](https://www.robocloudhub.tech/learn/blog/ros2-actions-deep-dive)
- [ROS 2 Python Launch Files: Complete Tutorial](https://www.robocloudhub.tech/learn/blog/ros2-launch-files-python)
- [Lint Launch: Catching ROS 2 Launch File Errors Before You Launch](https://www.robocloudhub.tech/learn/blog/lint-launch-static-checks-ros2-launch-files)

Other
- [ROS 2 Jazzy docs: Understanding actions](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Actions/Understanding-ROS2-Actions.html)
- [ROS 2 Jazzy docs: Launch tutorials](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Launch-Main.html)
- [ROS 2 Jazzy docs: Using substitutions](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Using-Substitutions.html)

Storm: `send_goal` with `--feedback` is an action client. Read Storm's launch file next to the substitutions tutorial: `truth_pose` only works with `mode:=slam`, and the file enforces that with a RuntimeError.

## Monday December 21

### ROS03: ROS 2 quality of service (55 minutes, Storm Phase 1 lab)
Concepts: ROS 2 quality of service.

RoboCloud Hub
- [ROS 2 Fundamentals, lesson 4: Quality of Service (QoS)](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/quality-of-service-qos)
- [ROS 2 QoS Profiles Explained: Reliability, Durability, Depth and Compatibility](https://www.robocloudhub.tech/learn/blog/ros2-qos-profiles-reliability-durability-compatibility)
- [ROS 2 DDS Networking: Discovery, QoS Profiles & Multi-Robot Fleets](https://www.robocloudhub.tech/learn/blog/ros2-dds-networking)

Other
- [ROS 2 Jazzy docs: Quality of Service settings](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Quality-of-Service-Settings.html)
- [ROS 2 Jazzy docs: rosbag2, overriding QoS policies](https://docs.ros.org/en/jazzy/How-To-Guides/Overriding-QoS-Policies-For-Recording-And-Playback.html)

Storm: `ros2 topic info -v` on the scan and map topics shows each endpoint's reliability and durability. Know which pairs are incompatible before reading any Nav2 log.

### ROS09: rosbag2 - record, inspect, analyze, replay (50 minutes, Storm Phase 1 lab)
Concepts: rosbag2 recording and analysis.

RoboCloud Hub
- [ROS 2 Advanced, lesson 4: ros2bag: Recording & Replaying Data](https://www.robocloudhub.tech/robotics-concepts/ros2-advanced/ros2bag-recording-replaying-data)
- [Rosbag2 in Jazzy: Composable Recording, Sent Timestamps and Service Replay](https://www.robocloudhub.tech/learn/blog/rosbag2-jazzy-composable-recorder-service-replay)
- [Robot Observability for ROS 2: Logs, Rosbags, Metrics, and Traces](https://www.robocloudhub.tech/learn/blog/robot-observability-ros2-logs-rosbags)

Other
- [ROS 2 Jazzy docs: Recording and playing back data](https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Recording-And-Playing-Back-Data/Recording-And-Playing-Back-Data.html)
- [ROS 2 Jazzy docs: rosbag2, overriding QoS policies](https://docs.ros.org/en/jazzy/How-To-Guides/Overriding-QoS-Policies-For-Recording-And-Playback.html)

Storm: The record command is in Phase 1 setup. Every before-and-after number in the report should come from a bag I can replay.

### E01: Homogeneous transforms, quaternions and gimbal lock (55 minutes, Storm Phase 1 lab)
Concepts: Homogeneous transform; Quaternion and Euler angles.

RoboCloud Hub
- [ROS 2 Advanced, lesson 1: TF2: The Transform Tree](https://www.robocloudhub.tech/robotics-concepts/ros2-advanced/tf2-the-transform-tree)
- [map, odom, and base_link: The Three Frames on a Mobile Robot](https://www.robocloudhub.tech/learn/blog/coordinate-frames-beginners)
- [Linear Algebra for Robotics: Vectors, Matrices, Eigenvalues, and SVD](https://www.robocloudhub.tech/learn/blog/linear-algebra-for-robotics)
- Browser lab: [TF Tree Playground](https://www.robocloudhub.tech/tools/tf)

Other
- [ROS 2 Jazzy docs: Quaternion fundamentals](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Quaternion-Fundamentals.html)
- [Visualizing quaternions, an explorable video series (Eater and 3Blue1Brown)](https://eater.net/quaternions)
- Modern Robotics (Lynch and Park): chapter 3, Rigid-Body Motions (Coursera course 1, Foundations of Robot Motion)
- Robotics, Vision and Control, 2nd edition (Corke): chapter 2, Representing Position and Orientation

Storm: The URC goal orientation (z 0.9238795, w 0.3826834) is a yaw-only quaternion. Convert it to degrees by hand before trusting any goal I send.

## Tuesday December 22

### P01: Forward and inverse kinematics, Jacobians and singularities (60 minutes, Storm Phase 1 lab)
Concepts: Forward and inverse kinematics; Jacobian and singularities; Singularity.

RoboCloud Hub
- [Robot Kinematics, lesson 1: Where is my hand? Forward Kinematics](https://www.robocloudhub.tech/robotics-concepts/robot-kinematics/where-is-my-hand-forward-kinematics)
- [Robot Kinematics, lesson 3: Inverse Kinematics: The Hard Part](https://www.robocloudhub.tech/robotics-concepts/robot-kinematics/inverse-kinematics-the-hard-part)
- [Robot Kinematics, lesson 4: Jacobians & Velocity Kinematics](https://www.robocloudhub.tech/robotics-concepts/robot-kinematics/jacobians-velocity-kinematics)
- [Robot Kinematics, lesson 5: Singularities: The Danger Zones](https://www.robocloudhub.tech/robotics-concepts/robot-kinematics/singularities-the-danger-zones)
- [Robot Jacobian Explained: Velocity Kinematics & Pseudoinverse IK](https://www.robocloudhub.tech/learn/blog/jacobian-robotics)
- [Denavit-Hartenberg (DH) Parameters Explained: theta, d, a, alpha with Python & URDF](https://www.robocloudhub.tech/learn/blog/dh-parameters-robotics)
- [Inverse Kinematics Explained for Robotics](https://www.robocloudhub.tech/learn/blog/inverse-kinematics-robotics)
- Browser lab: [Screw and Ellipsoid Lab](https://www.robocloudhub.tech/urdf/screw)
- Browser lab: [Arm Reach Map Lab](https://www.robocloudhub.tech/urdf/reach)

Other
- [Modern Robotics code library (GitHub)](https://github.com/NxRLab/ModernRobotics)
- Modern Robotics (Lynch and Park): chapters 4 to 6, Forward Kinematics, Velocity Kinematics and Statics, Inverse Kinematics (Coursera course 2, Robot Kinematics)
- Robotics, Vision and Control, 2nd edition (Corke): chapters 7 and 8, Robot Arm Kinematics and Manipulator Velocity

Storm: `storm_arm` has 3 revolute joints (`base_yaw_joint`, `shoulder_pitch_joint`, `elbow_pitch_joint`). Write its forward kinematics on paper and find the configurations where its Jacobian loses rank.

### P02: Configuration space and A* search (60 minutes, Storm Phase 1 lab)
Concepts: Configuration space and A* search; Configuration space.

RoboCloud Hub
- [Motion Planning, lesson 1: Configuration Space (C-Space)](https://www.robocloudhub.tech/robotics-concepts/motion-planning/configuration-space-c-space)
- [Motion Planning, lesson 2: Grid-Based Planning: A* & Dijkstra](https://www.robocloudhub.tech/robotics-concepts/motion-planning/grid-based-planning-a-dijkstra)
- [Navigation and SLAM, lesson 8: Path Planning Algorithms](https://www.robocloudhub.tech/robotics-concepts/navigation/path-planning-algorithms)
- [Path Planning Algorithms: A*, RRT*, PRM, Hybrid A*, Nav2](https://www.robocloudhub.tech/learn/blog/path-planning-deep-dive)
- [Nav2 Planner Server vs Controller Server](https://www.robocloudhub.tech/learn/blog/nav2-planner-server-vs-controller-server)
- [Motion Planning Curriculum: Search, Sampling, Optimization](https://www.robocloudhub.tech/learn/blog/motion-planning-curriculum)
- Browser lab: [Planner Comparison Lab](https://www.robocloudhub.tech/urdf/planners)

Other
- [Red Blob Games: Introduction to the A* Algorithm](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
- [Nav2 Jazzy docs: NavFn Planner](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/planners_plugins/configuring_navfn/)
- Modern Robotics (Lynch and Park): chapter 10, Motion Planning (configuration space obstacles and grid methods; Coursera course 4)

Storm: The global planner is NavFn. Read its parameter page and check which search it runs with the values in `nav2.yaml`.

### ROS11: Inside Nav2: costmap inflation and local trajectory scoring (60 minutes, Storm Phase 1 lab)
Concepts: Costmap inflation; Local trajectory rollout and scoring.

RoboCloud Hub
- [Nav2 Deep Dive, lesson 2: Layered Costmaps](https://www.robocloudhub.tech/robotics-concepts/nav2-deep-dive/layered-costmaps)
- [Nav2 Deep Dive, lesson 6: Controller Plugins Deep Dive](https://www.robocloudhub.tech/robotics-concepts/nav2-deep-dive/controller-plugins-deep-dive)
- [Navigation and SLAM, lesson 14: Dynamic Window Approach (DWA)](https://www.robocloudhub.tech/robotics-concepts/navigation/dynamic-window-approach-dwa)
- [Nav2 Deep Dive, lesson 8: Sending Goals & Debugging Movement](https://www.robocloudhub.tech/robotics-concepts/nav2-deep-dive/sending-goals-debugging-movement)
- [Nav2 Costmap 2D Explained: Global vs Local, Inflation, Layers & ROS 2 YAML Config](https://www.robocloudhub.tech/learn/blog/nav2-costmaps-explained)
- [Nav2 Local Controllers: DWB, MPPI, Regulated Pure Pursuit, and a Hand-Built MPC](https://www.robocloudhub.tech/learn/blog/nav2-local-controllers-dwb-mppi-rpp-mpc)
- [Nav2 Tuning Guide: Costmaps, Controllers, and Recovery Behaviors That Actually Work](https://www.robocloudhub.tech/learn/blog/nav2-tuning-guide)
- [Nav2 Costmap Inspector: Finding Which Layer Is Blocking Your Robot](https://www.robocloudhub.tech/learn/blog/nav2-costmap-inspector-layer-attribution)
- Browser lab: [Nav2 Costmap Sandbox](https://www.robocloudhub.tech/tools/costmap)
- Browser lab: [Navigation Lab](https://www.robocloudhub.tech/urdf/nav)
- Browser lab: [Nav2 params checker](https://www.robocloudhub.tech/tools/nav2-checker)
- Browser lab: [Nav2 Fault Lab](https://www.robocloudhub.tech/urdf/faults)

Other
- [Nav2 Jazzy docs: Inflation Layer parameters](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/costmap_2d/costmap_plugins/inflation/)
- [Nav2 Jazzy docs: Obstacle Layer parameters](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/costmap_2d/costmap_plugins/obstacle/)
- [Nav2 Jazzy docs: DWB Controller](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/controller_plugins/dwb_controller/)
- [Nav2 Jazzy docs: DWB kinematic parameters](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/controller_plugins/dwb_controller/dwb_params/kinematic/)
- [Nav2 Jazzy docs: Tuning Guide](https://docs.nav2.org/jazzy/configuration_and_development/tuning_guide/)

Storm: Know what each value does before changing any of them: footprint 0.64 m by 0.94 m, inflation 0.75 m ($0.75 / 0.05 = 15$ cells at 0.05 m resolution), DWB `max_vel_x` 0.3, lidar minimum range 1.0 m, obstacle layer `raytrace_max_range` 15.0.

## Monday December 28

### ROS05: tf2 transform tree and a URDF arm (65 minutes, Storm Phase 1 lab)
Concepts: tf2 transform tree; URDF and robot_state_publisher.

RoboCloud Hub
- [ROS 2 Advanced, lesson 1: TF2: The Transform Tree](https://www.robocloudhub.tech/robotics-concepts/ros2-advanced/tf2-the-transform-tree)
- [Simulation, lesson 1: URDF & XACRO](https://www.robocloudhub.tech/robotics-concepts/simulation/urdf-xacro)
- [Simulation, lesson 6: Advanced URDF & Xacro](https://www.robocloudhub.tech/robotics-concepts/simulation/advanced-urdf-xacro)
- [ROS 2 tf2 Transforms: Lookup, Broadcast, and Debug](https://www.robocloudhub.tech/learn/blog/ros2-tf2-transforms)
- [ROS 2 static_transform_publisher: Fixed TF Frames Explained](https://www.robocloudhub.tech/learn/blog/ros2-static-transform-publisher)
- [URDF for Beginners: Links, Joints & Robot Descriptions](https://www.robocloudhub.tech/learn/blog/urdf-for-beginners)
- [Automatic Inertia for Robot Links: From Density and Collision Shapes](https://www.robocloudhub.tech/learn/blog/automatic-inertia-from-density-meshes)
- Browser lab: [TF Tree Playground](https://www.robocloudhub.tech/tools/tf)
- Browser lab: [URDF checker](https://www.robocloudhub.tech/urdf/check)
- Browser lab: [Fix the URDF](https://www.robocloudhub.tech/urdf/challenge)

Other
- [ROS 2 Jazzy docs: tf2 tutorials](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Tf2-Main.html)
- [ROS 2 Jazzy docs: Debugging tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Debugging-Tf2-Problems.html)
- [ROS 2 Jazzy docs: URDF tutorials](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/URDF-Main.html)

Storm: Phase 2 preview: the `storm_arm` URDF has 0 `<inertial>` tags and a `world_joint` fixed to world. Run it through the URDF checker after the Phase 2 merge.

### ROS06: Executors, callback groups and lifecycle nodes (60 minutes, Storm Phase 1 lab)
Concepts: Executors and callback groups; Lifecycle (managed) nodes.

RoboCloud Hub
- [ROS 2 Advanced, lesson 2: Executors & Callback Groups](https://www.robocloudhub.tech/robotics-concepts/ros2-advanced/executors-callback-groups)
- [ROS 2 Fundamentals, lesson 7: Lifecycle Nodes](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/lifecycle-nodes)
- [ROS 2 Fundamentals, lesson 10: Component Nodes (Composition)](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/component-nodes-composition)
- [ROS 2 Executors and Callback Groups: Why Your Service Call Deadlocks and How to Fix It](https://www.robocloudhub.tech/learn/blog/ros2-executors-callback-groups-deadlocks-events-executor)
- [ROS 2 Composable Nodes & Component Containers](https://www.robocloudhub.tech/learn/blog/ros2-composable-nodes-containers)

Other
- [ROS 2 Jazzy docs: Executors](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Executors.html)
- [ROS 2 Jazzy docs: Using callback groups](https://docs.ros.org/en/jazzy/How-To-Guides/Using-callback-groups.html)
- [ROS 2 design article: Managed nodes (the lifecycle state machine)](https://design.ros2.org/articles/node_lifecycle.html)
- [Nav2 Jazzy docs: Lifecycle Manager](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/configuring_lifecycle_manager/)

Storm: The stack runs two lifecycle managers, `lifecycle_manager_navigation` and `lifecycle_manager_localization`. `ros2 lifecycle get` on each managed node shows which one failed to activate.

### P14: Statistics for robot evaluation: intervals, paired tests and trial counts (55 minutes, Storm Phase 1 lab)
Concepts: Confidence intervals for success rates; Paired policy comparison and trial counts.

RoboCloud Hub
- [Modern AI Robotics, lesson 24: Evaluating Robot AI Safely](https://www.robocloudhub.tech/robotics-concepts/modern-ai/evaluating-robot-ai-safely)
- [Reporting Robot Policy Results: Write Down the Measurement Conditions](https://www.robocloudhub.tech/learn/blog/reporting-robot-policy-results-measurement-conditions)
- [Rating Robot Policies on Real Robots: Blinded A/B Trials, Bradley-Terry and Why Success Rates Drift](https://www.robocloudhub.tech/learn/blog/robot-policy-blinded-ab-evaluation-bradley-terry-elo)
- [Checking a Benchmark for the Effect You Are Not Measuring](https://www.robocloudhub.tech/learn/blog/check-a-benchmark-for-the-effect-you-are-not-measuring)
- [Robot Benchmark Results That Changed When We Checked Them](https://www.robocloudhub.tech/learn/blog/robot-benchmark-results-that-changed-when-checked)

Other
- [Kress-Gazit et al.: Robot Learning as an Empirical Science: Best Practices for Policy Evaluation](https://arxiv.org/abs/2409.09491)
- [Agarwal et al.: Deep Reinforcement Learning at the Edge of the Statistical Precipice](https://arxiv.org/abs/2108.13264)

Storm: The Done-when line asks for Mark 0 to succeed in at least 8 of 10 simulation runs. Work out the 95% interval for 8 of 10, then decide how many runs the before-and-after numbers for the Nav2 fix need.

## Tuesday December 29

### P03: Sampling-based planning and trajectory time scaling (60 minutes, Storm Phase 2 lab)
Concepts: A*, RRT, probabilistic roadmap; Trajectory time scaling.

RoboCloud Hub
- [Motion Planning, lesson 3: Sampling-Based Planning: RRT & RRT*](https://www.robocloudhub.tech/robotics-concepts/motion-planning/sampling-based-planning-rrt-rrt)
- [Motion Planning, lesson 10: Informed RRT* and BIT*](https://www.robocloudhub.tech/robotics-concepts/motion-planning/informed-rrt-and-bit)
- [Motion Planning, lesson 4: Trajectory Optimization & MPC](https://www.robocloudhub.tech/robotics-concepts/motion-planning/trajectory-optimization-mpc)
- [Motion Planning, lesson 5: MoveIt 2 & OMPL in ROS 2](https://www.robocloudhub.tech/robotics-concepts/motion-planning/moveit-2-ompl-in-ros-2)
- [Motion Planning Algorithms: A*, RRT, RRT* & PRM Explained](https://www.robocloudhub.tech/learn/blog/motion-planning)
- [CHOMP vs STOMP vs OMPL for Robotics](https://www.robocloudhub.tech/learn/blog/chomp-vs-stomp-vs-ompl)
- [Scoring Robot Arm Trajectory Smoothness: Jerk, SPARC and Planned vs Executed](https://www.robocloudhub.tech/learn/blog/robot-arm-trajectory-smoothness-jerk-sparc)
- Browser lab: [Planner Comparison Lab](https://www.robocloudhub.tech/urdf/planners)
- Browser lab: [Trajectory Quality Lab](https://www.robocloudhub.tech/urdf/trajectory)

Other
- [Open Motion Planning Library documentation](https://ompl.kavrakilab.org/)
- [MoveIt docs: Motion Planning](https://moveit.picknik.ai/main/doc/concepts/motion_planning.html)
- Modern Robotics (Lynch and Park): chapter 9, Trajectory Generation, and chapter 10, Motion Planning (sampling methods)

Storm: Check which planning pipeline the `storm_arm` MoveIt config loads. The named poses `home` and `folded` are a ready start and goal pair.

### ROS08: ros2_control - hardware interfaces, controllers and the control loop (70 minutes, Storm Phase 2 lab)
Concepts: ros2_control hardware interface.

RoboCloud Hub
- [ROS 2 Fundamentals, lesson 8: ROS 2 Control](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/ros-2-control)
- [Control Systems, lesson 6: ros2_control Framework](https://www.robocloudhub.tech/robotics-concepts/control-systems/ros2-control-framework)
- [MoveIt 2, lesson 6: JTC & ros2_control Integration](https://www.robocloudhub.tech/robotics-concepts/moveit2/jtc-ros2-control-integration)
- [ros2_control Tutorial 2026: Hardware, YAML & MoveIt 2](https://www.robocloudhub.tech/learn/blog/ros2-control-guide)
- [Writing a Custom ros2_control Controller: Lifecycle, Real-Time Rules and Design](https://www.robocloudhub.tech/learn/blog/writing-custom-ros2-control-controller)
- [Controller Spawner Race Conditions in ros2_control + Gazebo: Arm and Gripper Won't Come Up](https://www.robocloudhub.tech/learn/blog/controller-spawner-race-condition-gazebo)

Other
- [ros2_control Jazzy docs: Getting Started](https://control.ros.org/jazzy/doc/getting_started/getting_started.html)
- [ros2_control Jazzy docs: Writing a Hardware Component](https://control.ros.org/jazzy/doc/ros2_control/hardware_interface/doc/writing_new_hardware_component.html)
- [ros2_control Jazzy docs: Mock Components](https://control.ros.org/jazzy/doc/ros2_control/hardware_interface/doc/mock_components_userdoc.html)
- [ros2_control Jazzy docs: joint_trajectory_controller](https://control.ros.org/jazzy/doc/ros2_controllers/joint_trajectory_controller/doc/userdoc.html)
- [ros2_control_demos (GitHub)](https://github.com/ros-controls/ros2_control_demos)

Storm: `storm_arm` runs `FakeArmSystem` mock hardware under its own `ros2_control_node` at `/controller_manager`. Read the mock components page, then list its interfaces with `ros2 control list_hardware_interfaces`.

### ROS12: Inside MoveIt 2: collision checking and trajectory timing (60 minutes, Storm Phase 2 lab)
Concepts: Planning scene and collision checking; Joint trajectory time parameterization.

RoboCloud Hub
- [MoveIt 2, lesson 1: MoveIt 2 Architecture](https://www.robocloudhub.tech/robotics-concepts/moveit2/moveit-2-architecture)
- [MoveIt 2, lesson 3: Collision Objects & Planning Scene](https://www.robocloudhub.tech/robotics-concepts/moveit2/collision-objects-planning-scene)
- [Manipulation, lesson 5: MoveIt 2 Planning Scene Deep Dive](https://www.robocloudhub.tech/robotics-concepts/manipulation/moveit-2-planning-scene-deep-dive)
- [ROS 2 Fundamentals, lesson 17: MoveIt 2 Integration](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/moveit-2-integration)
- [MoveIt 2 Planning Scene: Collision Objects & Pick-and-Place Obstacles](https://www.robocloudhub.tech/learn/blog/moveit-2-planning-scene-collision-objects)
- [MoveIt Task Constructor & Time Parameterization: Ruckig vs TOTG](https://www.robocloudhub.tech/learn/blog/moveit-task-constructor-time-parameterization)
- [MoveIt 2 Setup Assistant Tutorial: SRDF, Planning Groups & Controllers](https://www.robocloudhub.tech/learn/blog/moveit-2-setup-assistant)
- Browser lab: [MoveIt config maker](https://www.robocloudhub.tech/tools/moveit-config)
- Browser lab: [Robot Arm Pick and Place Lab](https://www.robocloudhub.tech/urdf/arm)

Other
- [MoveIt docs: Planning Scene Monitor](https://moveit.picknik.ai/main/doc/concepts/planning_scene_monitor.html)
- [MoveIt docs: Trajectory Processing (time parameterization)](https://moveit.picknik.ai/main/doc/concepts/trajectory_processing.html)
- [MoveIt docs: The move_group node](https://moveit.picknik.ai/main/doc/concepts/move_group.html)

Storm: `storm_arm`: planning group `arm`, end effector `tool0`, named poses `home` and `folded`. `demo.launch.py` defaults `use_sim_time` to false; know why that matters once the arm shares a clock with Gazebo.

## Monday January 4

### RS06: Hierarchical state machines, fault latching and safe stopping (60 minutes, Storm Phase 2 lab)
Concepts: Hierarchical state machine; Fail-safe design and fault latching; Emergency stop categories; Compute partitioning and safety architecture.

RoboCloud Hub
- [Navigation and SLAM, lesson 19: Behavior Planning & State Machines](https://www.robocloudhub.tech/robotics-concepts/navigation/behavior-planning-state-machines)
- [Visual Servoing, lesson 4: Autonomous Docking Pipeline](https://www.robocloudhub.tech/robotics-concepts/visual-servoing/autonomous-docking-pipeline)
- [Robot Behavior as Data: YAML State Machines and Fallback States](https://www.robocloudhub.tech/learn/blog/robot-behavior-as-data-yaml-state-machines)
- [Robot Fail-Safes & Watchdogs for Field Deployment](https://www.robocloudhub.tech/learn/blog/robot-fail-safe-watchdogs-field)
- [Runtime Assurance: The Safety Monitor That Watches Your Autonomy Stack](https://www.robocloudhub.tech/learn/blog/runtime-assurance-safety-monitor)
- [Robot Safety Standards & Certification](https://www.robocloudhub.tech/learn/blog/robot-safety-standards)
- [Safety-Critical Autonomy Curriculum](https://www.robocloudhub.tech/learn/blog/safety-critical-autonomy-curriculum)

Other
- [Embedded Interview Lab: Hierarchical state machines](https://embeddedinterviewlab.com/topics/hierarchical-state-machines/)
- [Embedded Interview Lab: Finite state machine fundamentals](https://embeddedinterviewlab.com/topics/fsm-fundamentals/)
- [Embedded Interview Lab: Safety mechanisms](https://embeddedinterviewlab.com/topics/safety-mechanisms/)
- [Embedded Interview Lab: Watchdog timer](https://embeddedinterviewlab.com/topics/watchdog/)
- [statecharts.dev: hierarchical state machines (statecharts) explained](https://statecharts.dev/)
- [Nav2 Jazzy docs: Collision Monitor](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/collision_monitor/)
- [Nav2 Jazzy docs: Velocity Smoother](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/configuring_velocity_smoother/)

Storm: Trace the stop path: `cmd_vel_nav` goes through the velocity smoother to `cmd_vel_checked` when the collision monitor runs (URC profile) and to `cmd_vel` when it does not. Decide which stop category each layer can give.

### C01: Registers, masks and volatile (50 minutes)
Concepts: Bit mask and shift; Read-modify-write; Memory-mapped registers; volatile; Atomic set and reset registers.

RoboCloud Hub
- [Embedded Systems, lesson 1: The Central Nervous System: Microcontrollers](https://www.robocloudhub.tech/robotics-concepts/embedded-systems/the-central-nervous-system-microcontrollers)
- [Embedded Systems, lesson 4: Interrupts & DMA](https://www.robocloudhub.tech/robotics-concepts/embedded-systems/interrupts-dma)
- [STM32 Bare-Metal Firmware Drivers: CMSIS, SPI/I2C/UART Registers, and Hardware Bring-Up](https://www.robocloudhub.tech/learn/blog/stm32-cmsis-firmware-drivers)
- Browser lab: [Embedded Timing Lab](https://www.robocloudhub.tech/urdf/embedded)

Other
- [Embedded Interview Lab: volatile and const](https://embeddedinterviewlab.com/topics/volatile-const/)
- [Embedded Interview Lab: Structs, unions and bit fields](https://embeddedinterviewlab.com/topics/structs-unions-bitfields/)
- [Embedded Interview Lab: GPIO](https://embeddedinterviewlab.com/topics/gpio/)
- [Embedded Interview Lab: Bit manipulation coding walkthroughs](https://embeddedinterviewlab.com/interview/coding/bits/)
- [Embedded Interview Lab: Interrupts and priorities](https://embeddedinterviewlab.com/topics/interrupts-priorities/)

### C02: Integer promotion, overflow and saturation (50 minutes)
Concepts: Integer promotion and usual arithmetic conversions; Signed overflow; Undefined, unspecified and implementation-defined behavior; Saturating arithmetic.

Note: RoboCloud Hub has no lesson on integer promotion or overflow; Embedded Interview Lab and the CERT rules cover it.

Other
- [Embedded Interview Lab: Data types and memory](https://embeddedinterviewlab.com/topics/data-types-memory/)
- [SEI CERT C: INT02-C, Understand integer conversion rules](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/recommendations/integers-int/int02-c)
- [SEI CERT C: INT30-C, Unsigned integer operations do not wrap](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/integers-int/int30-c)
- [SEI CERT C: INT31-C, Integer conversions do not lose or misinterpret data](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/integers-int/int31-c)
- [SEI CERT C: INT32-C, Operations on signed integers do not overflow](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/integers-int/int32-c/)

## Tuesday January 5

### M02: Quadrature encoders and velocity from a wrapping counter (50 minutes)
Concepts: Quadrature decoding; Signed modular velocity.

RoboCloud Hub
- [Electronics and Instrumentation, lesson 2: Sensor Integration](https://www.robocloudhub.tech/robotics-concepts/electronics-instrumentation/sensor-integration)
- [Differential Drive Kinematics 101: From Wheel Speeds to cmd_vel](https://www.robocloudhub.tech/learn/blog/differential-drive-kinematics-101)
- [Reading a Sensor Correctly: ADC Resolution, Noise and Filtering](https://www.robocloudhub.tech/learn/blog/reading-sensors-adc-resolution-noise-filtering)
- Browser lab: [Motor and Drivetrain Lab](https://www.robocloudhub.tech/urdf/motors)
- Browser lab: [Sensor Noise Lab](https://www.robocloudhub.tech/urdf/sensors)

Other
- [Embedded Interview Lab: Timers and PWM](https://embeddedinterviewlab.com/topics/timers-pwm/)

### M03: PID with anti-windup, filters and step-response metrics (65 minutes)
Concepts: PID and anti-windup; Discretizing a first-order filter; Step response metrics.

RoboCloud Hub
- [Control Systems, lesson 1: PID Control Mastery](https://www.robocloudhub.tech/robotics-concepts/control-systems/pid-control-mastery)
- [Control Systems, lesson 14: Control Keywords Explained](https://www.robocloudhub.tech/robotics-concepts/control-systems/control-keywords-explained)
- [PID Control for Beginners: P, I, D Without the Panic](https://www.robocloudhub.tech/learn/blog/pid-control-beginners)
- [PID vs LQR vs MPC: Robot Control Comparison with Python Code](https://www.robocloudhub.tech/learn/blog/pid-vs-lqr-vs-mpc)
- [Torque Control in Discrete Time: Zero-Order Hold and Inertia-Aware Damping](https://www.robocloudhub.tech/learn/blog/zero-order-hold-torque-control-stability)
- Browser lab: [Control Lab](https://www.robocloudhub.tech/urdf/control)

Other
- [Feedback Systems (Astrom and Murray), free book: PID control chapter, including integrator windup](https://fbswiki.org/wiki/index.php/Feedback_Systems:_An_Introduction_for_Scientists_and_Engineers)

### M04: Model from a step test, tune it, and cascade the loops (60 minutes)
Concepts: First-order plus dead-time model; Cascade control.

RoboCloud Hub
- [Control Systems, lesson 12: System Identification](https://www.robocloudhub.tech/robotics-concepts/control-systems/system-identification)
- [Control Systems, lesson 1: PID Control Mastery](https://www.robocloudhub.tech/robotics-concepts/control-systems/pid-control-mastery)
- [PID vs LQR vs MPC: Robot Control Comparison with Python Code](https://www.robocloudhub.tech/learn/blog/pid-vs-lqr-vs-mpc)
- Browser lab: [Control Lab](https://www.robocloudhub.tech/urdf/control)

Other
- [Skogestad, Simple analytic rules for model reduction and PID controller tuning (SIMC rules, half rule)](https://skoge.folk.ntnu.no/publications/2003/tuningPID/)
- [Feedback Systems (Astrom and Murray), free book: PID control chapter, including integrator windup](https://fbswiki.org/wiki/index.php/Feedback_Systems:_An_Introduction_for_Scientists_and_Engineers)

## Thursday January 7

### P04: LQR and model predictive control (65 minutes)
Concepts: Linear Quadratic Regulator; Model predictive control.

RoboCloud Hub
- [Control Systems, lesson 2: LQR (Linear Quadratic Regulator)](https://www.robocloudhub.tech/robotics-concepts/control-systems/lqr-linear-quadratic-regulator)
- [Control Systems, lesson 3: Model Predictive Control (MPC)](https://www.robocloudhub.tech/robotics-concepts/control-systems/model-predictive-control-mpc)
- [Control Systems, lesson 4: MPC: Full Mathematical Derivation](https://www.robocloudhub.tech/robotics-concepts/control-systems/mpc-full-mathematical-derivation)
- [Motion Planning, lesson 4: Trajectory Optimization & MPC](https://www.robocloudhub.tech/robotics-concepts/motion-planning/trajectory-optimization-mpc)
- [PID vs LQR vs MPC: Robot Control Comparison with Python Code](https://www.robocloudhub.tech/learn/blog/pid-vs-lqr-vs-mpc)
- [Model Predictive Control (MPC)](https://www.robocloudhub.tech/learn/blog/model-predictive-control)
- [Learned vs Classical Local Control: PPO, LQR, P-Control and an MPC That Got 4x Faster](https://www.robocloudhub.tech/learn/blog/learned-vs-classical-local-control-ppo-lqr-mpc)
- Browser lab: [Control Lab](https://www.robocloudhub.tech/urdf/control)

Other
- [Underactuated Robotics (Tedrake): chapter 8, Linear Quadratic Regulators](https://underactuated.mit.edu/lqr.html)
- [Underactuated Robotics (Tedrake): chapter 10, Trajectory Optimization (includes model predictive control)](https://underactuated.mit.edu/trajopt.html)

### P05: Behavior cloning, DAgger and action chunking (65 minutes)
Concepts: Behavior cloning; Action chunking transformer, diffusion policy.

RoboCloud Hub
- [Modern AI Robotics, lesson 8: ACT & Diffusion Policy](https://www.robocloudhub.tech/robotics-concepts/modern-ai/act-diffusion-policy)
- [Diffusion Policy, lesson 8: Debugging Failed Policies](https://www.robocloudhub.tech/robotics-concepts/diffusion-policy/debugging-failed-policies)
- [Manipulation, lesson 19: Learning-Based Manipulation](https://www.robocloudhub.tech/robotics-concepts/manipulation/learning-based-manipulation)
- [Behavior Cloning Explained: The Baseline Every Robot Learns From](https://www.robocloudhub.tech/learn/blog/behavior-cloning-explained)
- [DAgger: Train on the States the Policy Actually Visits](https://www.robocloudhub.tech/learn/blog/dagger-dataset-aggregation)
- [From Imitation to RL: Behavior Cloning, DAgger, and Offline-to-Online Fine-Tuning](https://www.robocloudhub.tech/learn/blog/behavior-cloning-dagger-offline-to-online-rl)
- [Robot Demonstration Data Quality: What Actually Trains](https://www.robocloudhub.tech/learn/blog/robot-demonstration-data-quality)
- [Robot Learning Curriculum: BC, DAgger, PPO, and Sim-to-Real](https://www.robocloudhub.tech/learn/blog/reinforcement-learning-curriculum)

Other
- [ARES: UR3 mobile pick and place, the rover-plus-arm reference repo (whole-body controller, cloning, DAgger)](https://github.com/darshmenon/pickplace-rl-mobile-manipulator)
- [LeRobot (GitHub)](https://github.com/huggingface/lerobot)
- [Ross, Gordon, Bagnell: A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning (DAgger)](https://arxiv.org/abs/1011.0686)
- [Zhao et al.: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (Action Chunking with Transformers)](https://arxiv.org/abs/2304.13705)

Storm: DAgger on Storm (later work, off unless assigned) uses Nav2 as the expert. This lab is the theory behind that plan.

### E02: Calibrating a sensor with Gauss-Newton (50 minutes)
Concepts: Gauss-Newton calibration.

RoboCloud Hub
- [Robot Kinematics, lesson 8: Kinematic Calibration](https://www.robocloudhub.tech/robotics-concepts/robot-kinematics/kinematic-calibration)
- [Nonlinear Least Squares Solvers: Ceres & g2o for Robotics](https://www.robocloudhub.tech/learn/blog/nonlinear-solvers-ceres-g2o)
- [Sensor Calibration Techniques](https://www.robocloudhub.tech/learn/blog/sensor-calibration)
- [Robot Calibration & Accuracy Improvement](https://www.robocloudhub.tech/learn/blog/robot-kinematic-calibration)

Other
- [Ceres Solver: Non-linear Least Squares tutorial](https://ceres-solver.org/nnls_tutorial.html)

## After January 7, in this order (break pace, or when a class project or Storm needs the lab)

### P06: Q-learning and domain randomization (60 minutes)
Concepts: Reinforcement learning; Sim-to-real gap and domain randomization.

RoboCloud Hub
- [Reinforcement Learning, lesson 1: Foundations: The MDP Framework](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/foundations-the-mdp-framework)
- [Reinforcement Learning, lesson 2: Q-Learning & Value Functions](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/q-learning-value-functions)
- [Digital Twins, lesson 2: Sim-to-Real Gap & Domain Randomisation](https://www.robocloudhub.tech/robotics-concepts/digital-twins/sim-to-real-gap-domain-randomisation)
- [Reinforcement Learning, lesson 9: Sim-to-Real Transfer](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/sim-to-real-transfer)
- [Domain Randomization for Physical AI: Real Ranges, ADR, and Why VLA Sim-to-Real Still Breaks on Contact](https://www.robocloudhub.tech/learn/blog/domain-randomization-physical-ai)
- [Sim-to-Real Transfer Learning](https://www.robocloudhub.tech/learn/blog/sim-to-real-transfer)

Other
- [Hugging Face Deep Reinforcement Learning Course (unit 2 builds Q-learning)](https://huggingface.co/learn/deep-rl-course/unit0/introduction)
- [Tobin et al.: Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](https://arxiv.org/abs/1703.06907)
- Reinforcement Learning: An Introduction, 2nd edition (Sutton and Barto): chapter 3, Finite Markov Decision Processes, and chapter 6, Temporal-Difference Learning (section 6.5, Q-learning)

### P17: Base and arm together: whole-body control and residual policies (65 minutes)
Concepts: Whole-body control of a mobile manipulator; Residual policy learning.

RoboCloud Hub
- [Manipulation, lesson 18: Mobile Manipulation](https://www.robocloudhub.tech/robotics-concepts/manipulation/mobile-manipulation)
- [ROS 2 Fundamentals, lesson 18: Mobile Manipulation Bringup](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/mobile-manipulation-bringup)
- [Whole-Body Control for Mobile Manipulators: Augmented Jacobian, Weighted DLS, and Task Priorities](https://www.robocloudhub.tech/learn/blog/whole-body-control-mobile-manipulators)
- [Mobile Manipulation with Learned Policies](https://www.robocloudhub.tech/learn/blog/learned-policies-mobile-manipulation)
- [Residual RL and Latent Action Models: Two Ways to Avoid Training From Scratch](https://www.robocloudhub.tech/learn/blog/residual-rl-latent-action-models)
- [How Precisely Must a Mobile Manipulator Stop? Navigation Hand-Over Tolerance](https://www.robocloudhub.tech/learn/blog/mobile-manipulator-base-stop-tolerance-navigation-handover)
- [Nav2 + MoveIt 2 Integration: Mobile Pick-and-Place in ROS 2](https://www.robocloudhub.tech/learn/blog/nav2-moveit2-integration)
- Browser lab: [Mobile Manipulator Lab](https://www.robocloudhub.tech/urdf/mobile-manipulator)

Other
- [ARES: UR3 mobile pick and place, the rover-plus-arm reference repo (whole-body controller, cloning, DAgger)](https://github.com/darshmenon/pickplace-rl-mobile-manipulator)
- [Silver et al.: Residual Policy Learning](https://arxiv.org/abs/1812.06298)
- [Johannink et al.: Residual Reinforcement Learning for Robot Control](https://arxiv.org/abs/1812.03201)
- Modern Robotics (Lynch and Park): chapter 13, Wheeled Mobile Robots (mobile manipulation section; Coursera course 6 is the mobile manipulation capstone)

### P07: Training neural networks: backpropagation, convolution and early stopping (70 minutes)
Concepts: Backpropagation and gradient descent; Convolutional networks; Validation split and early stopping.

RoboCloud Hub
- [Modern AI Robotics, lesson 1: Deep Learning Foundations](https://www.robocloudhub.tech/robotics-concepts/modern-ai/deep-learning-foundations)
- [Neural Networks in Robotics: A Complete Guide](https://www.robocloudhub.tech/learn/blog/neural-networks-robotics)
- [Training Neural Networks for Robotics: A Terminology Guide](https://www.robocloudhub.tech/learn/blog/training-neural-networks-robotics)

Other
- [Stanford CS231n notes: Backpropagation](https://cs231n.github.io/optimization-2/)
- [Stanford CS231n notes: Convolutional networks](https://cs231n.github.io/convolutional-networks/)
- [Stanford CS231n notes: Learning and evaluation](https://cs231n.github.io/neural-networks-3/)
- Deep Learning (Goodfellow, Bengio, Courville): chapter 6 (section 6.5, back-propagation), chapter 7 (section 7.8, early stopping), chapter 9, Convolutional Networks

### P08: Object detection and segmentation: overlap, suppression and average precision (55 minutes)
Concepts: Intersection over union and non-maximum suppression; Average precision; Segmentation overlap metrics.

RoboCloud Hub
- [Computer Vision, lesson 3: Deep Learning Perception](https://www.robocloudhub.tech/robotics-concepts/computer-vision/deep-learning-perception)
- [Computer Vision, lesson 11: Instance Segmentation](https://www.robocloudhub.tech/robotics-concepts/computer-vision/instance-segmentation)
- [YOLO Perception, lesson 1: YOLO Architecture & Why Robotics Uses It](https://www.robocloudhub.tech/robotics-concepts/yolo-perception/yolo-architecture-why-robotics-uses-it)
- [Object Detection for Robotics](https://www.robocloudhub.tech/learn/blog/object-detection-robotics)
- [Detection vs Segmentation vs Bounding Boxes: What Computer Vision Actually Outputs](https://www.robocloudhub.tech/learn/blog/detection-vs-segmentation-computer-vision)
- [Region Proposal Networks & Anchor Boxes: Inside Two-Stage Object Detectors](https://www.robocloudhub.tech/learn/blog/region-proposal-networks-anchor-boxes)
- [Perception & Vision Curriculum: See, Locate, Hand Off](https://www.robocloudhub.tech/learn/blog/perception-vision-curriculum)

Other
- [COCO detection evaluation (how average precision is computed)](https://cocodataset.org/#detection-eval)
- [Redmon et al.: You Only Look Once: Unified, Real-Time Object Detection](https://arxiv.org/abs/1506.02640)

### P09: Attention, transformers and action chunking (70 minutes)
Concepts: Attention and transformers; Action chunking transformer, diffusion policy.

RoboCloud Hub
- [Modern AI Robotics, lesson 2: Transformers for Robotics](https://www.robocloudhub.tech/robotics-concepts/modern-ai/transformers-for-robotics)
- [Modern AI Robotics, lesson 3: Self-Attention vs Cross-Attention](https://www.robocloudhub.tech/robotics-concepts/modern-ai/self-attention-vs-cross-attention)
- [Modern AI Robotics, lesson 8: ACT & Diffusion Policy](https://www.robocloudhub.tech/robotics-concepts/modern-ai/act-diffusion-policy)
- [Computer Vision, lesson 8: Vision Transformers (ViT)](https://www.robocloudhub.tech/robotics-concepts/computer-vision/vision-transformers-vit)
- [Cross-Attention vs Self-Attention in Robot Policies](https://www.robocloudhub.tech/learn/blog/cross-attention-robot-policies)
- [ACT Explained: Action Chunking with Transformers for Robot Manipulation](https://www.robocloudhub.tech/learn/blog/act-action-chunking-transformers)
- [Building a Minimal Robotics Transformer (Tutorial)](https://www.robocloudhub.tech/learn/blog/minimal-robotics-transformer)

Other
- [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/)
- [Vaswani et al.: Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [Zhao et al.: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (Action Chunking with Transformers)](https://arxiv.org/abs/2304.13705)

### P15: Action Chunking with Transformers in full: the variational part (75 minutes)
Concepts: Conditional variational autoencoder for action chunking.

RoboCloud Hub
- [Modern AI Robotics, lesson 8: ACT & Diffusion Policy](https://www.robocloudhub.tech/robotics-concepts/modern-ai/act-diffusion-policy)
- [ACT Explained: Action Chunking with Transformers for Robot Manipulation](https://www.robocloudhub.tech/learn/blog/act-action-chunking-transformers)
- [ACT vs Diffusion Policy: Which Robot Learning Method Wins?](https://www.robocloudhub.tech/learn/blog/act-vs-diffusion-policy)
- [LeRobot ACT Pick-and-Place: How Many Demonstrations Do You Need?](https://www.robocloudhub.tech/learn/blog/lerobot-act-pick-place-demonstrations)

Other
- [LeRobot (GitHub)](https://github.com/huggingface/lerobot)
- [Zhao et al.: Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (Action Chunking with Transformers)](https://arxiv.org/abs/2304.13705)
- [Kingma and Welling: Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114)
- Deep Learning (Goodfellow, Bengio, Courville): chapter 20 (section 20.10.3, variational autoencoders)

### P10: Diffusion policy: learning to denoise actions (70 minutes)
Concepts: Denoising diffusion; Action chunking transformer, diffusion policy.

RoboCloud Hub
- [Diffusion Policy, lesson 1: What Is Diffusion Policy?](https://www.robocloudhub.tech/robotics-concepts/diffusion-policy/what-is-diffusion-policy)
- [Diffusion Policy, lesson 2: UNet vs Transformer Backbone](https://www.robocloudhub.tech/robotics-concepts/diffusion-policy/unet-vs-transformer-backbone)
- [Diffusion Policy, lesson 3: Training on Demonstrations](https://www.robocloudhub.tech/robotics-concepts/diffusion-policy/training-on-demonstrations)
- [Diffusion Policy, lesson 4: Faster Inference: DDIM & Consistency Policy](https://www.robocloudhub.tech/robotics-concepts/diffusion-policy/faster-inference-ddim-consistency-policy)
- [Diffusion Policy Denoising Explained: What Does a Noisy Action Trajectory Mean?](https://www.robocloudhub.tech/learn/blog/diffusion-policy-denoising-explained)
- [Diffusion Policy Tutorial 2026: DDPM Robot Imitation Learning with LeRobot & PyTorch](https://www.robocloudhub.tech/learn/blog/diffusion-policy-tutorial)
- [Flow Matching vs Diffusion Policy: Why π0 is Faster](https://www.robocloudhub.tech/learn/blog/flow-matching-vs-diffusion-policy)

Other
- [Lilian Weng: What are Diffusion Models?](https://lilianweng.github.io/posts/2021-07-11-diffusion-models/)
- [Ho, Jain, Abbeel: Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239)
- [Chi et al.: Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](https://arxiv.org/abs/2303.04137)
- [Song, Meng, Ermon: Denoising Diffusion Implicit Models](https://arxiv.org/abs/2010.02502)

### P11: Policy gradients, advantage estimation and Proximal Policy Optimization (65 minutes)
Concepts: Policy gradient and proximal policy optimization; Generalized advantage estimation.

RoboCloud Hub
- [Reinforcement Learning, lesson 3: Policy Gradients: Direct Optimization](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/policy-gradients-direct-optimization)
- [Reinforcement Learning, lesson 4: PPO Math: Policy Gradient from First Principles](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/ppo-math-policy-gradient-from-first-principles)
- [Reinforcement Learning, lesson 5: Actor-Critic Methods](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/actor-critic-methods)
- [Reinforcement Learning, lesson 8: Debugging RL Training](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/debugging-rl-training)
- [PPO Explained: Proximal Policy Optimization for Robot Learning](https://www.robocloudhub.tech/learn/blog/proximal-policy-optimization-explained)
- [TD(lambda), n-Step Returns and GAE: How Critics Are Trained in Robot RL](https://www.robocloudhub.tech/learn/blog/td-lambda-returns-gae-critic-training-robot-rl)
- [Robot Learning Curriculum: BC, DAgger, PPO, and Sim-to-Real](https://www.robocloudhub.tech/learn/blog/reinforcement-learning-curriculum)

Other
- [Spinning Up: Intro to Policy Optimization](https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html)
- [Spinning Up: Vanilla Policy Gradient](https://spinningup.openai.com/en/latest/algorithms/vpg.html)
- [Spinning Up: Proximal Policy Optimization](https://spinningup.openai.com/en/latest/algorithms/ppo.html)
- [Schulman et al.: Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347)
- [Schulman et al.: High-Dimensional Continuous Control Using Generalized Advantage Estimation](https://arxiv.org/abs/1506.02438)
- Reinforcement Learning: An Introduction, 2nd edition (Sutton and Barto): chapter 13, Policy Gradient Methods, and chapter 12, Eligibility Traces (lambda-returns, the idea under generalized advantage estimation)

### P16: Off-policy actor-critics: Soft Actor-Critic and Truncated Quantile Critics (75 minutes)
Concepts: Soft actor-critic and truncated quantile critics; Experience replay and target networks.

RoboCloud Hub
- [Reinforcement Learning, lesson 5: Actor-Critic Methods](https://www.robocloudhub.tech/robotics-concepts/reinforcement-learning/actor-critic-methods)
- [Soft Actor-Critic (SAC) Explained: Off-Policy RL for Robot Manipulation](https://www.robocloudhub.tech/learn/blog/soft-actor-critic-sac-explained)
- [Why Off-Policy RL Training Collapses on Robot Arms: TQC, Entropy Coefficient, Terminations and Normalisation](https://www.robocloudhub.tech/learn/blog/off-policy-rl-training-stability-manipulation-tqc-entropy)
- [Update-to-Data Ratio: Training a Robot Critic More Per Sample With REDQ and DroQ](https://www.robocloudhub.tech/learn/blog/update-to-data-ratio-sample-efficiency-redq-droq-robot-rl)

Other
- [Spinning Up: Soft Actor-Critic](https://spinningup.openai.com/en/latest/algorithms/sac.html)
- [Haarnoja et al.: Soft Actor-Critic](https://arxiv.org/abs/1801.01290)
- [Haarnoja et al.: Soft Actor-Critic Algorithms and Applications (automatic entropy temperature)](https://arxiv.org/abs/1812.05905)
- [Kuznetsov et al.: Controlling Overestimation Bias with Truncated Mixture of Continuous Distributional Quantile Critics (TQC)](https://arxiv.org/abs/2005.04269)
- [Mnih et al.: Playing Atari with Deep Reinforcement Learning (experience replay)](https://arxiv.org/abs/1312.5602)

### P12: Vision-language-action models: action tokens and language conditioning (65 minutes)
Concepts: Vision-language-action models and action tokenization.

RoboCloud Hub
- [Foundation Models, lesson 1: What Are Foundation Models in Robotics?](https://www.robocloudhub.tech/robotics-concepts/foundation-models/what-are-foundation-models-in-robotics)
- [Foundation Models, lesson 2: RT-2: Robotic Transformer](https://www.robocloudhub.tech/robotics-concepts/foundation-models/rt-2-robotic-transformer)
- [Foundation Models, lesson 3: OpenVLA & Open-Source VLAs](https://www.robocloudhub.tech/robotics-concepts/foundation-models/openvla-open-source-vlas)
- [Vision-Language Models, lesson 4: From VLM to VLA: Adding Actions](https://www.robocloudhub.tech/robotics-concepts/vision-language-models/from-vlm-to-vla-adding-actions)
- [Foundation Models, lesson 10: From Language Model to Robot Policy: What Changes at Each Step](https://www.robocloudhub.tech/robotics-concepts/foundation-models/from-language-model-to-robot-policy-what-changes-at-each-step)
- [Tokenizing Robot Actions: Quantile Binning, Vocabulary Reuse, and Why 256 Bins](https://www.robocloudhub.tech/learn/blog/action-tokenization-robot-policies)
- [VLA Tutorial 2026: Vision-Language-Action Models Explained](https://www.robocloudhub.tech/learn/blog/vla-models-robotics-2025)
- [OpenVLA vs OpenPI: Which Open-Weight VLA to Fine-Tune](https://www.robocloudhub.tech/learn/blog/openvla-openpi-open-weight-vla)
- [Putting a VLA Into a ROS 2 Stack: Policy Node, Async Inference and a Reflex Loop](https://www.robocloudhub.tech/learn/blog/vla-policy-node-ros2-async-inference-reflex-loop)

Other
- [Brohan et al.: RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818)
- [Kim et al.: OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246)
- [Black et al.: π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164)
- [Pertsch et al.: FAST: Efficient Action Tokenization for Vision-Language-Action Models](https://arxiv.org/abs/2501.09747)

### P13: World models: learn the dynamics, then plan with them (60 minutes)
Concepts: World models and sampling-based model predictive control.

RoboCloud Hub
- [World Models, lesson 1: What Is a World Model?](https://www.robocloudhub.tech/robotics-concepts/world-models/what-is-a-world-model)
- [World Models, lesson 2: Latent Dynamics: PlaNet and Dreamer](https://www.robocloudhub.tech/robotics-concepts/world-models/latent-dynamics-planet-and-dreamer)
- [World Models, lesson 5: Planning With a Learned World Model](https://www.robocloudhub.tech/robotics-concepts/world-models/planning-with-a-learned-world-model)
- [Motion Planning, lesson 8: Model Predictive Path Integral (MPPI)](https://www.robocloudhub.tech/robotics-concepts/motion-planning/model-predictive-path-integral-mppi)
- [World Models for Robot Planning](https://www.robocloudhub.tech/learn/blog/world-models-robotics)
- [Model-Based Reinforcement Learning](https://www.robocloudhub.tech/learn/blog/model-based-rl-robotics)
- [World Models Curriculum: Predict, Imagine, Then Act](https://www.robocloudhub.tech/learn/blog/world-models-curriculum)

Other
- [Chua et al.: Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models (sampling-based planning with a learned model)](https://arxiv.org/abs/1805.12114)
- [Ha and Schmidhuber: World Models](https://arxiv.org/abs/1803.10122)
- [Hafner et al.: Mastering Diverse Domains through World Models (DreamerV3)](https://arxiv.org/abs/2301.04104)
- [Hansen et al.: TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828)
- Reinforcement Learning: An Introduction, 2nd edition (Sutton and Barto): chapter 8, Planning and Learning with Tabular Methods (learn a model, then plan with it)

### E03: The Kalman filter - gain, noise tuning and innovation (60 minutes)
Concepts: Kalman filter; Kalman gain; Process noise (Q) and measurement noise (R); Innovation.

RoboCloud Hub
- [Sensor Fusion, lesson 2: Kalman Filter Fundamentals](https://www.robocloudhub.tech/robotics-concepts/sensor-fusion/kalman-filter-fundamentals)
- [Control Systems, lesson 5: Kalman Filters](https://www.robocloudhub.tech/robotics-concepts/control-systems/kalman-filters)
- [Kalman Filters Explained: A Practical Guide](https://www.robocloudhub.tech/learn/blog/kalman-filters-guide)
- [Kalman Filters Explained: Sensor Fusion & State Estimation](https://www.robocloudhub.tech/learn/blog/kalman-filters)
- [State Estimation Curriculum: Kalman, Particles, Fusion](https://www.robocloudhub.tech/learn/blog/state-estimation-curriculum)
- Browser lab: [Kalman Filter Visualizer](https://www.robocloudhub.tech/tools/kalman)
- Browser lab: [Sensor Noise Lab](https://www.robocloudhub.tech/urdf/sensors)

Other
- [Kalman and Bayesian Filters in Python (free book, Jupyter notebooks)](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)
- Robotics, Vision and Control, 2nd edition (Corke): chapter 6, Localization

### E04: Observability, complementary filters and the extended Kalman filter (60 minutes)
Concepts: Observability; Complementary filter; Extended Kalman filter; Jacobian.

RoboCloud Hub
- [Sensor Fusion, lesson 3: Extended & Unscented Kalman Filters](https://www.robocloudhub.tech/robotics-concepts/sensor-fusion/extended-unscented-kalman-filters)
- [Sensor Fusion, lesson 9: EKF Math: Predict, Update, Jacobians](https://www.robocloudhub.tech/robotics-concepts/sensor-fusion/ekf-math-predict-update-jacobians)
- [Navigation and SLAM, lesson 2: EKF Robot Localization (robot_localization)](https://www.robocloudhub.tech/robotics-concepts/navigation/ekf-robot-localization-robot-localization)
- [Sensor Fusion, lesson 5: ROS 2 robot_localization Package](https://www.robocloudhub.tech/robotics-concepts/sensor-fusion/ros-2-robot-localization-package)
- [EKF vs UKF for ROS 2 Robot Localization](https://www.robocloudhub.tech/learn/blog/ekf-vs-ukf-robot-localization)
- [robot_localization ROS 2: EKF, UKF, GPS & IMU Sensor Fusion Setup Guide](https://www.robocloudhub.tech/learn/blog/robot-localization-package-ros2)
- [Why Did Sensor Fusion Make Odometry Worse? Honest Covariance, Health Gates and Offline Stress Tests](https://www.robocloudhub.tech/learn/blog/sensor-fusion-honest-covariance-health-gate-calibration-ros2)
- Browser lab: [State Estimation Lab](https://www.robocloudhub.tech/urdf/estimation)

Other
- [Kalman and Bayesian Filters in Python (free book, Jupyter notebooks)](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)
- [robot_localization (GitHub, with its documentation)](https://github.com/cra-ros-pkg/robot_localization)
- Robotics, Vision and Control, 2nd edition (Corke): chapter 6, Localization

### E05: Unscented transform and particle filters (60 minutes)
Concepts: Unscented Kalman filter; Particle filter.

RoboCloud Hub
- [Navigation and SLAM, lesson 3: Particle Filter Localization](https://www.robocloudhub.tech/robotics-concepts/navigation/particle-filter-localization)
- [Sensor Fusion, lesson 3: Extended & Unscented Kalman Filters](https://www.robocloudhub.tech/robotics-concepts/sensor-fusion/extended-unscented-kalman-filters)
- [Particle Filters Guide: Monte Carlo Localization Explained](https://www.robocloudhub.tech/learn/blog/particle-filters)
- [AMCL in ROS 2 Nav2: Particle Filter Localization & Tuning](https://www.robocloudhub.tech/learn/blog/amcl-explained-ros2)
- Browser lab: [AMCL Particle Filter Lab](https://www.robocloudhub.tech/urdf/mcl)

Other
- [Kalman and Bayesian Filters in Python (free book, Jupyter notebooks)](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)
- [Nav2 Jazzy docs: AMCL](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/others/configuring_amcl/)

### E06: Camera model, reprojection error and Perspective-n-Point (55 minutes)
Concepts: Pinhole camera model; Intrinsics and extrinsics; Reprojection error; Perspective-n-Point.

RoboCloud Hub
- [Computer Vision, lesson 1: The Robot Eye: Digital Image Fundamentals](https://www.robocloudhub.tech/robotics-concepts/computer-vision/the-robot-eye-digital-image-fundamentals)
- [Visual Servoing, lesson 3: ArUco Marker Detection in ROS 2](https://www.robocloudhub.tech/robotics-concepts/visual-servoing/aruco-marker-detection-in-ros-2)
- [Pose Estimation & Tracking](https://www.robocloudhub.tech/learn/blog/pose-estimation-robotics)
- [AprilTag & Fiducial Markers: Localization and Hand-Eye Calibration Explained](https://www.robocloudhub.tech/learn/blog/apriltag-fiducial-markers)
- [SLAM Preflight Checks: Camera Intrinsics, Depth Units and IMU Alignment Before You Blame the Algorithm](https://www.robocloudhub.tech/learn/blog/slam-preflight-camera-intrinsics-depth-units-imu-alignment)
- Browser lab: [Camera and Depth Health Lab](https://www.robocloudhub.tech/urdf/perception)

Other
- [OpenCV: Camera Calibration](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html)
- [OpenCV: Perspective-n-Point pose computation](https://docs.opencv.org/4.x/d5/d1f/calib3d_solvePnP.html)
- Computer Vision: A Modern Approach, 2nd edition (Forsyth and Ponce): chapter 1, Geometric Camera Models (section 1.2, intrinsic and extrinsic parameters; section 1.3, camera calibration)
- Robotics, Vision and Control, 2nd edition (Corke): chapter 11, Image Formation

### E07: Homographies, stereo depth and convolution (60 minutes)
Concepts: Homography; Stereo disparity; Convolution.

RoboCloud Hub
- [Computer Vision, lesson 10: Stereo Vision & Disparity](https://www.robocloudhub.tech/robotics-concepts/computer-vision/stereo-vision-disparity)
- [Computer Vision, lesson 2: Feature Detection & Matching](https://www.robocloudhub.tech/robotics-concepts/computer-vision/feature-detection-matching)
- [Stereo Rectification & Epipolar Geometry for Robotics](https://www.robocloudhub.tech/learn/blog/stereo-rectification-epipolar-geometry)
- [Depth Estimation & Stereo Vision](https://www.robocloudhub.tech/learn/blog/depth-estimation)

Other
- [OpenCV: Basic concepts of the homography explained with code](https://docs.opencv.org/4.x/d9/dab/tutorial_homography.html)
- [OpenCV: Depth Map from Stereo Images](https://docs.opencv.org/4.x/dd/d53/tutorial_py_depthmap.html)
- Computer Vision: A Modern Approach, 2nd edition (Forsyth and Ponce): chapter 4 (section 4.1.1, convolution) and chapter 7 (section 7.2, binocular reconstruction and image rectification)
- Robotics, Vision and Control, 2nd edition (Corke): chapter 14, Using Multiple Images

### E08: Optical flow and occupancy grids (60 minutes)
Concepts: Optical flow; Occupancy grid.

RoboCloud Hub
- [Computer Vision, lesson 4: Optical Flow: Sensing Motion](https://www.robocloudhub.tech/robotics-concepts/computer-vision/optical-flow-sensing-motion)
- [Navigation and SLAM, lesson 4: Occupancy Grid Mapping](https://www.robocloudhub.tech/robotics-concepts/navigation/occupancy-grid-mapping)
- [How an Occupancy Grid Is Built: Log-Odds, Ray Casting and What map_server Reads](https://www.robocloudhub.tech/learn/blog/occupancy-grid-mapping-log-odds-ray-casting-map-server)
- [First Map in Gazebo with SLAM Toolbox](https://www.robocloudhub.tech/learn/blog/first-map-gazebo-slam-toolbox)
- Browser lab: [SLAM Lab](https://www.robocloudhub.tech/urdf/slam)

Other
- [OpenCV: Optical Flow](https://docs.opencv.org/4.x/d4/dee/tutorial_optical_flow.html)

### E09: Pose graphs, loop closure and drift (60 minutes)
Concepts: Simultaneous localization and mapping; Loop closure.

RoboCloud Hub
- [SLAM, lesson 4: Graph-Based SLAM & Loop Closure](https://www.robocloudhub.tech/robotics-concepts/slam/graph-based-slam-loop-closure)
- [Navigation and SLAM, lesson 6: Graph-Based SLAM (g2o)](https://www.robocloudhub.tech/robotics-concepts/navigation/graph-based-slam-g2o)
- [SLAM, lesson 5: ROS 2 slam_toolbox & ORB-SLAM3](https://www.robocloudhub.tech/robotics-concepts/slam/ros-2-slam-toolbox-orb-slam3)
- [SLAM Back-End Optimization Explained: Pose Graphs, g2o, GTSAM & iSAM2](https://www.robocloudhub.tech/learn/blog/slam-back-end-optimization)
- [Loop Closure in SLAM: Place Recognition, False Positives and the Closure That Ruins a Map](https://www.robocloudhub.tech/learn/blog/loop-closure-place-recognition-scan-context-false-positives)
- [SLAM Toolbox ROS 2: Complete Guide to Mapping and Localization](https://www.robocloudhub.tech/learn/blog/slam-toolbox-ros2)
- [SLAM Trajectory Evaluation: ATE, RPE, RMSE & evo Toolkit](https://www.robocloudhub.tech/learn/blog/slam-trajectory-evaluation-ate-rpe)
- Browser lab: [SLAM Lab](https://www.robocloudhub.tech/urdf/slam)

Other
- [Grisetti, Kummerle, Stachniss, Burgard, A Tutorial on Graph-Based SLAM (PDF)](https://www.ipb.uni-bonn.de/wp-content/papercite-data/pdf/grisetti10titsmag.pdf)
- [SLAM Toolbox (GitHub)](https://github.com/SteveMacenski/slam_toolbox)

### E10: Point clouds: voxel filter, RANSAC plane and clustering (65 minutes)
Concepts: Voxel downsampling of point clouds; RANSAC plane fitting; Euclidean clustering.

RoboCloud Hub
- [Point Cloud Processing, lesson 1: What Is a Point Cloud?](https://www.robocloudhub.tech/robotics-concepts/point-cloud-processing/what-is-a-point-cloud)
- [Point Cloud Processing, lesson 3: Filtering & Downsampling](https://www.robocloudhub.tech/robotics-concepts/point-cloud-processing/filtering-downsampling)
- [Point Cloud Processing, lesson 4: Ground Segmentation with RANSAC](https://www.robocloudhub.tech/robotics-concepts/point-cloud-processing/ground-segmentation-with-ransac)
- [Point Cloud Processing, lesson 5: Clustering: Turning Points Into Objects](https://www.robocloudhub.tech/robotics-concepts/point-cloud-processing/clustering-turning-points-into-objects)
- [Point Cloud Processing & 3D Perception](https://www.robocloudhub.tech/learn/blog/point-cloud-processing)
- [Perception to Nav2 Costmaps: LiDAR, Depth Cameras, and YOLO Detections](https://www.robocloudhub.tech/learn/blog/perception-to-nav2-costmaps)
- Browser lab: [Point Cloud Lab](https://www.robocloudhub.tech/urdf/pointcloud)

Other
- [Open3D: Point cloud tutorial (voxel downsampling, plane segmentation, DBSCAN clustering)](https://www.open3d.org/docs/release/tutorial/geometry/pointcloud.html)

### E11: Scan matching with Iterative Closest Point (60 minutes)
Concepts: Iterative closest point scan matching.

RoboCloud Hub
- [Point Cloud Processing, lesson 6: Registration: ICP, NDT, and GICP](https://www.robocloudhub.tech/robotics-concepts/point-cloud-processing/registration-icp-ndt-and-gicp)
- [Scan Matching for SLAM: ICP vs NDT vs Correlative, and Why Each One Drifts](https://www.robocloudhub.tech/learn/blog/scan-matching-icp-ndt-correlative-slam-front-end)
- [Lidar Odometry in ROS 2: KISS-ICP vs LIO-SAM vs RKO-LIO, Measured Against Ground Truth](https://www.robocloudhub.tech/learn/blog/lidar-odometry-kiss-icp-lio-sam-rko-lio)

Other
- [Open3D: ICP registration](https://www.open3d.org/docs/release/tutorial/pipelines/icp_registration.html)

### E12: Image-based visual servoing (60 minutes)
Concepts: Image-based visual servoing.

RoboCloud Hub
- [Visual Servoing, lesson 1: What is Visual Servoing?](https://www.robocloudhub.tech/robotics-concepts/visual-servoing/what-is-visual-servoing)
- [Visual Servoing, lesson 2: The Interaction Matrix (Image Jacobian)](https://www.robocloudhub.tech/robotics-concepts/visual-servoing/the-interaction-matrix-image-jacobian)
- [Visual Servoing, lesson 5: Tuning, Debugging & Real-World Tips](https://www.robocloudhub.tech/robotics-concepts/visual-servoing/tuning-debugging-real-world-tips)
- [Computer Vision, lesson 5: Visual Servoing: Control by Vision](https://www.robocloudhub.tech/robotics-concepts/computer-vision/visual-servoing-control-by-vision)
- [Visual Servoing & Image-Based Control](https://www.robocloudhub.tech/learn/blog/visual-servoing)
- [What Is Computer Vision and Visual Servoing?](https://www.robocloudhub.tech/learn/blog/computer-vision-visual-servoing)

Other
- [Chaumette and Hutchinson, Visual servo control, Part I: Basic approaches](https://hal.archives-ouvertes.fr/inria-00350283)
- Robotics, Vision and Control, 2nd edition (Corke): chapter 15, Vision-Based Control

### ROS07: A C++ node and a custom message, built with colcon (75 minutes)
Concepts: rclcpp node built with colcon; Custom interfaces (msg and srv).

RoboCloud Hub
- [ROS 2 Fundamentals, lesson 15: Custom Messages, Services & Actions](https://www.robocloudhub.tech/robotics-concepts/ros2-fundamentals/custom-messages-services-actions)
- [Python vs C++ in Robotics: Speed, ROS 2 (rclpy vs rclcpp), and When to Use Each](https://www.robocloudhub.tech/learn/blog/python-vs-cpp-robotics)
- [The Legible ROS 2 Node: Thin Nodes, Declared Interfaces and NoDL](https://www.robocloudhub.tech/learn/blog/legible-ros2-node-thin-nodes-nodl-interfaces)
- Browser lab: [ROS 2 Workspace Lab](https://www.robocloudhub.tech/urdf/ide)

Other
- [ROS 2 Jazzy docs: Writing a simple publisher and subscriber (C++)](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Writing-A-Simple-Cpp-Publisher-And-Subscriber.html)
- [ROS 2 Jazzy docs: Creating custom msg and srv files](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Custom-ROS2-Interfaces.html)
- [ROS 2 Jazzy docs: Using colcon to build packages](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Colcon-Tutorial.html)
- [ROS 2 Jazzy docs: ament_cmake user documentation](https://docs.ros.org/en/jazzy/How-To-Guides/Ament-CMake-Documentation.html)

### ROS10: Integration - a PID joint controller node, simulated joint, launch (75 minutes)
Concepts: ROS 2 nodes and topics; ROS 2 launch files; ROS 2 quality of service.

RoboCloud Hub
- [Control Systems, lesson 1: PID Control Mastery](https://www.robocloudhub.tech/robotics-concepts/control-systems/pid-control-mastery)
- [Control Systems, lesson 6: ros2_control Framework](https://www.robocloudhub.tech/robotics-concepts/control-systems/ros2-control-framework)
- [Writing a Custom ros2_control Controller: Lifecycle, Real-Time Rules and Design](https://www.robocloudhub.tech/learn/blog/writing-custom-ros2-control-controller)
- [Latest-Sample vs History Reads in a Robot Control Loop](https://www.robocloudhub.tech/learn/blog/latest-sample-vs-history-reads-robot-control-loop)
- [Synchronous Control Cycles and a Transport-Agnostic Core](https://www.robocloudhub.tech/learn/blog/synchronous-control-cycle-transport-agnostic-core)
- Browser lab: [Control Lab](https://www.robocloudhub.tech/urdf/control)

Other
- [ros2_control Jazzy docs: PID Controller](https://control.ros.org/jazzy/doc/ros2_controllers/pid_controller/doc/userdoc.html)

### RS07: Behavior trees for robot tasks (50 minutes)
Concepts: Behavior tree.

RoboCloud Hub
- [Nav2 Deep Dive, lesson 4: Behavior Tree Navigator](https://www.robocloudhub.tech/robotics-concepts/nav2-deep-dive/behavior-tree-navigator)
- [Navigation and SLAM, lesson 20: Nav2 BT Navigator & Behavior Trees](https://www.robocloudhub.tech/robotics-concepts/navigation/nav2-bt-navigator-behavior-trees)
- [Behavior Trees in Robotics: BehaviorTree.CPP, Groot, Nav2 BT Navigator](https://www.robocloudhub.tech/learn/blog/behavior-trees)
- [Pause, Resume and Cancel in Robot Task Trees](https://www.robocloudhub.tech/learn/blog/behavior-tree-pause-resume-cancel-robot-tasks)
- [Groot2 for BehaviorTree.CPP: Editor, Live Monitor, Breakpoints and the Publisher You Should Lock Down](https://www.robocloudhub.tech/learn/blog/groot2-behaviortree-cpp-editor-monitor-breakpoints-publisher)
- Browser lab: [Nav2 Behavior Tree Editor](https://www.robocloudhub.tech/tools/behavior-tree-editor)

Other
- [BehaviorTree.CPP docs](https://www.behaviortree.dev/docs/intro)
- [Nav2 Jazzy docs: Nav2 Behavior Trees](https://docs.nav2.org/jazzy/getting_started/nav2_behavior_trees/)
- [Nav2 Jazzy docs: Behavior-Tree Navigator](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/configuring_bt_navigator/)
- [Colledanchise and Ogren: Behavior Trees in Robotics and AI: An Introduction (free book)](https://arxiv.org/abs/1709.00084)

### X01: Quantization for edge inference (55 minutes)
Concepts: Quantization; Post-training quantization versus quantization-aware training.

RoboCloud Hub
- [YOLO Perception, lesson 3: TensorRT Export for Jetson](https://www.robocloudhub.tech/robotics-concepts/yolo-perception/tensorrt-export-for-jetson)
- [Modern AI Robotics, lesson 23: Deploying AI on Real Robots](https://www.robocloudhub.tech/robotics-concepts/modern-ai/deploying-ai-on-real-robots)
- [TensorRT Optimization for Robot Policies: Export, Calibration, and Engine Building](https://www.robocloudhub.tech/learn/blog/tensorrt-optimization-robot-policies)
- [Edge AI for Robotics: TensorRT, OpenVINO & Embedded ML](https://www.robocloudhub.tech/learn/blog/edge-ai-robotics)
- [Profiling Robot Policy Latency: Nsight, TensorRT Traces, and Why 200ms Kills Contact Control](https://www.robocloudhub.tech/learn/blog/profiling-robot-policy-latency)

Other
- [PyTorch docs: Quantization](https://docs.pytorch.org/docs/stable/quantization.html)
- [Jacob et al.: Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference](https://arxiv.org/abs/1712.05877)
- [Nagel et al.: A White Paper on Neural Network Quantization](https://arxiv.org/abs/2106.08295)

### X02: Compute budgets, roofline, latency and energy (55 minutes)
Concepts: Multiply-accumulate; Arithmetic intensity and roofline; Latency versus throughput; Energy per inference.

RoboCloud Hub
- [Modern AI Robotics, lesson 23: Deploying AI on Real Robots](https://www.robocloudhub.tech/robotics-concepts/modern-ai/deploying-ai-on-real-robots)
- [GPU & Compute for Robotics: Onboard, Workstation, and Cloud: What You Actually Need (2026)](https://www.robocloudhub.tech/learn/blog/robotics-compute-guide-2026)
- [CPU vs GPU vs NPU: An Introduction to Convenient Compute](https://www.robocloudhub.tech/learn/blog/cpu-vs-gpu-vs-npu)
- [Benchmarking Compute Hardware for ROS 2: Latency, Throughput, Power](https://www.robocloudhub.tech/learn/blog/ros2-hardware-benchmarking-latency-throughput-power)
- [Profiling Robot Policy Latency: Nsight, TensorRT Traces, and Why 200ms Kills Contact Control](https://www.robocloudhub.tech/learn/blog/profiling-robot-policy-latency)

Other
- [Williams, Waterman, Patterson, Roofline: An Insightful Visual Performance Model (Berkeley technical report)](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.html)

### X04: Model export, operator fallback and DMA cache coherence (55 minutes)
Concepts: ONNX, TensorRT, TensorFlow Lite; Operator fallback; Direct memory access and cache coherence.

RoboCloud Hub
- [YOLO Perception, lesson 3: TensorRT Export for Jetson](https://www.robocloudhub.tech/robotics-concepts/yolo-perception/tensorrt-export-for-jetson)
- [Embedded Systems, lesson 4: Interrupts & DMA](https://www.robocloudhub.tech/robotics-concepts/embedded-systems/interrupts-dma)
- [TensorRT Optimization for Robot Policies: Export, Calibration, and Engine Building](https://www.robocloudhub.tech/learn/blog/tensorrt-optimization-robot-policies)
- [NVIDIA Jetson Orin ROS 2 Setup: Complete Guide for Robotics (2026)](https://www.robocloudhub.tech/learn/blog/jetson-orin-ros2-setup)
- [ROS 2 Accelerated Memory Transport: Keeping Data on the GPU](https://www.robocloudhub.tech/learn/blog/ros2-accelerated-memory-transport-gpu-buffers)

Other
- [ONNX Runtime docs: Execution Providers (how operators fall back between providers)](https://onnxruntime.ai/docs/execution-providers/)
- [Embedded Interview Lab: DMA (direct memory access)](https://embeddedinterviewlab.com/topics/dma/)
