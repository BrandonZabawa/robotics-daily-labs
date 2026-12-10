# EMB10: Wireless Telemetry Link: joint position and battery telemetry streamed from the microcontroller to a PC over a radio link (RoboCloud lesson: Wireless Communication and Telemetry)

| Field | Value |
|---|---|
| Plan week | 10 |
| Language | C++17 (arm-none-eabi-g++ on target, g++ on host) |
| Runs on | Renode with a simulated serial radio link; real ESP32 or Bluetooth later |
| Done when | Packet loss and latency measured at 3 link quality levels; the PC dashboard keeps showing correct joint angles |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
