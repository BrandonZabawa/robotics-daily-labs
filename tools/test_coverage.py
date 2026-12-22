"""Tests for tools/coverage.py. Run: python -m pytest tools/test_coverage.py"""
import datetime as dt
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import coverage as c  # noqa: E402

SHEET, SKILLS, LABS = c.load()  # stops here if a skill's on_sheet mark is wrong


def test_tally_counts_each_group_and_the_whole():
    sheet = {"a": "AI", "b": "AI", "c": "Embedded"}
    assert c.tally(sheet, {"a", "c", "not on the sheet"}) == {
        "AI": (1, 2), "Middle layer": (0, 0), "Embedded": (1, 1), "Whole sheet": (2, 3)}


def test_groups_add_up_to_the_sheet():
    t = c.tally(SHEET, set(SHEET))
    assert sum(t[g][1] for g in c.GROUPS[:3]) == t["Whole sheet"][1] == len(SHEET)


def test_no_skill_is_listed_twice_in_a_project():
    seen = [(r["project"], r["skill"]) for r in SKILLS]
    assert len(seen) == len(set(seen))


def test_every_project_fills_weeks_1_to_12_once():
    for p in c.PROJECTS:
        weeks = []
        for span in dict.fromkeys(r["weeks"] for r in SKILLS if r["project"] == p):
            a, _, b = span.partition("-")
            weeks += range(int(a), int(b or a) + 1)
        assert weeks == list(range(1, 13)), p


def test_lab_order_holds_every_lab_once_and_respects_prerequisites():
    order = [i for part in c.lab_plan(SKILLS, LABS) for i in part]
    assert sorted(order) == sorted(l["id"] for l in LABS)
    dated = len(c.lab_plan(SKILLS, LABS)[0])  # the dated labs keep the order of OPERATING_PLAN.md
    after = c.prerequisites()
    for n, i in enumerate(order[dated:], dated):
        assert all(a in order[:n] for a in after[i]), i


def test_weeks_skip_spring_break():
    assert c.end_of_week(1) == dt.date(2027, 1, 17)
    assert c.end_of_week(9) == dt.date(2027, 3, 14)
    assert c.end_of_week(10) == dt.date(2027, 3, 28)
    assert c.end_of_week(12) == dt.date(2027, 4, 11)


def test_class_projects_file_is_current():
    text = (c.ROOT / c.DOC).read_text()
    blocks = {f"skills {p}": c.skills_block(p, SKILLS, LABS) for p in c.PROJECTS}
    blocks["coverage"] = c.coverage_block(SHEET, SKILLS, LABS)
    blocks["labs"] = c.labs_block(SKILLS, LABS)
    assert c.refresh(text, blocks) == text, "run python tools/coverage.py"
