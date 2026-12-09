# EMB20: micro-ROS Node: a microcontroller publishes joint states and takes velocity commands from a ROS 2 computer through a micro-ROS agent

| Field | Value |
|---|---|
| Plan week | 20 |
| Language | C++17 (arm-none-eabi-g++ on target, g++ on host) |
| Runs on | Renode or NUCLEO, with the ROS 2 Humble container |
| Done when | Round-trip latency measured over 1,000 messages; rqt graph shows the node |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
