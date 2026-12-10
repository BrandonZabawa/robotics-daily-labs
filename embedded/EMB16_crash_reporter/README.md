# EMB16: Crash Reporter: a watchdog plus a hard fault handler that prints the registers and the reset cause

| Field | Value |
|---|---|
| Plan week | 16 |
| Language | C++17 (arm-none-eabi-g++ on target, g++ on host) |
| Runs on | Renode |
| Done when | 5 injected crashes each diagnosed |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
