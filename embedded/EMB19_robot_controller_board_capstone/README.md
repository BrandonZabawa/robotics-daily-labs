# EMB19: Robot Controller Board Capstone: one NUCLEO firmware that reads the motion sensor, runs the servo loop, reports over CAN FD and wireless telemetry, and boots through your bootloader (RoboCloud lesson 11)

| Field | Value |
|---|---|
| Plan week | 19 |
| Language | C++17 (arm-none-eabi-g++ on target, g++ on host) |
| Runs on | Renode, then NUCLEO |
| Done when | Runs 10 minutes with every subsystem active, a crash is reported, and an update installs and rolls back |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
