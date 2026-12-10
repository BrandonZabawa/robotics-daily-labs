# S17: Safety Watchdog in C++: heartbeat, joint limit, current limit and temperature monitor for the arm and later ZDog

| Field | Value |
|---|---|
| Plan week | 25 |
| Language | C++17 (g++) |
| Runs on | Real SO-ARM101, tested on the bench first |
| Done when | 5 injected fault types (message loss, over-current, over-temperature, joint limit, stuck joint) each stop motion within 50 milliseconds, measured |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
