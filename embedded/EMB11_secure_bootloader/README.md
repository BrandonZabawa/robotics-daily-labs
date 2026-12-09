# EMB11: Secure Bootloader: boots only signed firmware and refuses tampered or older images

| Field | Value |
|---|---|
| Plan week | 12 |
| Language | C++17 (arm-none-eabi-g++ on target, g++ on host) |
| Runs on | Renode |
| Done when | Rejects 10 of 10 tampered images |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
