# S7: Camera Calibration and Chess-Board Pose for Gambit: your own checkerboard calibration, then board pose

| Field | Value |
|---|---|
| Plan week | 10 |
| Language | Python 3 (C++ port optional) |
| Runs on | Real camera with Gambit's board |
| Done when | Reprojection error under 0.5 pixel and within 10% of OpenCV calibrateCamera; board pose within 5 mm and 2 degrees at 30 cm |

## Rules

- You write this from scratch. Nothing in this folder is a solution.
- Record the measured number from the Done-when line in `RESULT.md` with the command that produced it.
- Reference solutions (where they exist) live in the private solutions repository.
