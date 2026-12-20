"""Tests for tools/scoreboard.py on made-up logs. Run: python -m pytest tools/test_scoreboard.py"""
import csv
import datetime as dt
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import scoreboard as sb  # noqa: E402

D = dt.date
LOG = ["date", "block", "planned_start", "actual_start", "block_minutes", "deep_minutes", "interruptions", "focus", "work", "output"]


def write(folder, name, header, rows):
    with open(folder / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def make(tmp, log, deliverables=(), bank=(), attempts=()):
    t = tmp / "tracking"
    t.mkdir(parents=True)
    write(t, "deep_work_log.csv", LOG, log)
    write(t, "deliverables.csv", ["id", "deliverable", "area", "due", "done", "evidence"], deliverables)
    write(t, "interview_bank.csv", ["id", "date_added", "source", "topic", "type", "question", "answer_notes"], bank)
    write(t, "interview_log.csv", ["date", "question_id", "mode", "seconds", "score", "note"], attempts)
    return tmp


def test_one_week(tmp_path):
    log = [
        ["2026-12-20", "W", "", "", 240, 200, 0, 8, "labs", "ROS01 ROS02 ROS04"],
        ["2026-12-21", "A", "08:00", "08:12", 120, 110, 1, 7, "labs", "ROS03"],
        ["2026-12-21", "B", "10:30", "10:30", 110, 100, 0, 8, "labs", "ROS09"],
        ["2026-12-22", "A", "08:00", "08:05", 120, 120, 0, 9, "labs", "P01"],
        ["2026-12-22", "B", "10:30", "10:35", 110, 90, 2, 6, "labs", ""],
        ["2026-12-25", "W", "", "", 60, 60, 0, 7, "interview", "20 questions"],
        ["2026-12-26", "W", "", "", 240, 150, 0, 8, "interview", "30 questions"],
        ["2026-12-27", "W", "", "", 240, 90, 1, 6, "interview", "mock"],
    ]
    deliverables = [["D1", "a", "labs", "2026-12-21", "2026-12-21", ""], ["D2", "b", "labs", "2026-12-22", "2026-12-23", ""],
                    ["D3", "c", "storm", "2026-12-24", "", ""], ["D4", "d", "storm", "2026-12-30", "", ""]]
    bank = [["Q1", "2026-12-21", "ROS03", "QoS", "concept", "?", ""], ["Q2", "2026-12-22", "P01", "IK", "math", "?", ""],
            ["Q3", "2026-12-26", "P02", "A*", "code", "?", ""]]
    attempts = [["2026-12-21", "Q1", "spoken", 90, 1, ""], ["2026-12-22", "Q1", "spoken", 80, 2, ""],
                ["2026-12-26", "Q1", "spoken", 70, 3, ""], ["2026-12-27", "Q1", "spoken", 60, 2, ""],
                ["2026-12-22", "Q2", "paper", 200, 3, ""], ["2026-12-26", "Q2", "paper", 180, 3, ""],
                ["2026-12-26", "Q3", "paper", 300, 1, ""], ["2026-12-26", "Q3", "paper", 250, 2, ""]]
    s = sb.compute(make(tmp_path, log, deliverables, bank, attempts), D(2026, 12, 23), today=D(2026, 12, 28))
    assert (s["start"], s["end"]) == (D(2026, 12, 21), D(2026, 12, 27))
    assert abs(s["total"] - 12.0) < 1e-9 and abs(s["weekday"] - 8.0) < 1e-9
    assert s["missed"] == [D(2026, 12, 24)], "Wednesday and Thursday were both empty"
    assert s["streak"] == 3
    assert s["delay"] == 5.0
    assert s["unbroken"] == 150
    assert abs(s["per_hour"] - 4 / 12) < 1e-9
    assert s["outputs"] == (6, 7)
    assert abs(s["rate"] - 1 / 3) < 1e-9 and [r["id"] for r in s["late"]] == ["D2"] and [r["id"] for r in s["missing"]] == ["D3"]
    assert s["consistent"] == (1, 3), "only Q1 has three scored days at 2 or more"
    assert len(s["attempts"]) == 8 and abs(s["mean_score"] - 17 / 8) < 1e-9
    assert s["peak"][8]["focus"] == [7, 9] and s["peak"][10]["focus"] == [8, 6]
    assert s["verdict"].startswith("Hold"), "the week of Dec 14 is partial, so no call yet"
    text = sb.render(s)
    assert "MISS  True deep hours: 12.0" in text and "Two empty days in a row" in text


def full_weeks(first_monday, weeks, deep_per_day):
    rows = []
    for k in range(7 * weeks):
        d = first_monday + dt.timedelta(days=k)
        rows.append([d.isoformat(), "A", "08:00", "08:00", 230, deep_per_day, 0, 8, "labs", "done"])
    return rows


def test_level_up_and_deload(tmp_path):
    monday = D(2027, 1, 4)
    up = sb.compute(make(tmp_path / "up", full_weeks(monday, 2, 180)), D(2027, 1, 12), today=D(2027, 1, 18))
    assert abs(up["total"] - 21.0) < 1e-9 and up["verdict"].startswith("Level up")
    down = sb.compute(make(tmp_path / "down", full_weeks(monday, 2, 120)), D(2027, 1, 12), today=D(2027, 1, 18))
    assert down["verdict"].startswith("Deload")
    live = sb.compute(make(tmp_path / "live", full_weeks(monday, 2, 180)), D(2027, 1, 12), today=D(2027, 1, 15))
    assert live["verdict"].startswith("Week in progress")


def test_empty_files(tmp_path):
    s = sb.compute(make(tmp_path, []), D(2026, 12, 21), today=D(2026, 12, 21))
    assert s["total"] == 0 and s["missed"] == [] and s["rate"] is None
    assert "Week in progress" in sb.render(s)
