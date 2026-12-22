#!/usr/bin/env python3
"""How much of the prep sheet the three class projects and the daily labs cover.

Reads curriculum/project_skills.csv (which project uses which skill, in which weeks),
curriculum/concepts.csv (the prep sheet) and curriculum/labs.csv (which lab teaches what).

    python tools/coverage.py           # print the numbers and refresh the marked parts of CLASS_PROJECTS.md
    python tools/coverage.py --check   # change nothing; fail if CLASS_PROJECTS.md is out of date

A project skill counts when I set it up, run it and measure a result. A lab skill counts when the lab is scored.
Every number is a plan until the work is done.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = "CLASS_PROJECTS.md"
PROJECTS = {"coach": "FG AI-Coach", "mario": "Super Mario 64 agent", "gambit": "Mobile Gambit"}
EMBEDDED = {"C++ and bare-metal", "Drivers and protocols", "Real-time and Linux", "Reliability and systems", "Hardware and electronics"}
MIDDLE = {"ROS 2", "Control and motion", "Control", "Maps"}
GROUPS = ["AI", "Middle layer", "Embedded", "Whole sheet"]
HOURS_PER_WEEK = 4          # one window a week per class (OPERATING_PLAN.md)
LAB_HOURS_PER_WEEK = 8      # Wednesday and Friday, when Project Storm is out of the plan
LAB_FACTOR = 1.4            # real time over nominal lab time (OPERATING_PLAN.md)
START, BREAK = dt.date(2027, 1, 11), dt.date(2027, 3, 15)


def read(rel):
    with open(ROOT / rel, newline="") as f:
        return list(csv.DictReader(f))


def group(layer):
    return "Embedded" if layer in EMBEDDED else "Middle layer" if layer in MIDDLE else "AI"


def load():
    sheet = {r["term"]: group(r["layer"]) for r in read("curriculum/concepts.csv")}
    skills = read("curriculum/project_skills.csv")
    wrong = [r["skill"] for r in skills if (r["on_sheet"] == "yes") != (r["skill"] in sheet)]
    if wrong:
        sys.exit("project_skills.csv: on_sheet does not match curriculum/concepts.csv for: " + ", ".join(wrong))
    return sheet, skills, read("curriculum/labs.csv")


def tally(sheet, covered):
    """{group: (covered, total)} for the skills in `covered`."""
    out = {}
    for g in GROUPS:
        terms = [t for t, x in sheet.items() if g in (x, "Whole sheet")]
        out[g] = (sum(t in covered for t in terms), len(terms))
    return out


def pct(pair):
    return f"{100 * pair[0] / pair[1]:.0f}%"


def first_week(row):
    return int(row["weeks"].split("-")[0])


def lab_plan(skills, labs):
    """Labs already dated before classes, labs the projects need (earliest need first), and the rest."""
    concepts = {l["id"]: l["concepts"].split("; ") for l in labs}
    after = prerequisites()
    dates, order = {}, []
    for r in read("resources/lab_resources.csv"):
        if r["lab_id"] not in dates:
            dates[r["lab_id"]] = r["plan_date"]
            order.append(r["lab_id"])
    dated = [i for i in order if not dates[i].startswith("after")]
    need = {}
    for r in skills:
        for i in teaching(r["skill"], concepts):
            need[i] = min(need.get(i, 99), first_week(r))
    placed, wanted = set(dated), []

    def place(i, out):
        if i in placed:
            return
        for a in after[i]:
            place(a, out)
        placed.add(i)
        out.append(i)

    for i in sorted(need, key=lambda i: (need[i], order.index(i) if i in order else 99)):
        place(i, wanted)
    rest = []
    for i in order + list(concepts):
        place(i, rest)
    return dated, wanted, rest


def teaching(skill, concepts):
    """The lab to do for a skill: the first one on the schedule that teaches it."""
    return [i for i, c in concepts.items() if skill in c][:1]


def prerequisites():
    import json
    meta = [json.loads(p.read_text())["metadata"]["rdl"] for p in sorted((ROOT / "labs").rglob("*.ipynb"))]
    ids = {m["id"] for m in meta}
    return {m["id"]: [a for a in m["after"] if a in ids] for m in meta}


def lab_hours(ids, labs):
    minutes = {l["id"]: int(l["minutes"]) for l in labs}
    return sum(minutes[i] for i in ids) * LAB_FACTOR / 60


def end_of_week(n):
    """Sunday that ends working week n (spring break is not a working week)."""
    d = START + dt.timedelta(weeks=n - 1)
    if d >= BREAK:
        d += dt.timedelta(weeks=1)
    return d + dt.timedelta(days=6)


def day(d):
    return f"{d:%B} {d.day}"


def scenarios(sheet, skills, labs):
    concepts = {l["id"]: l["concepts"].split("; ") for l in labs}
    dated, wanted, _ = lab_plan(skills, labs)
    used = {r["skill"] for r in skills}

    def with_labs(ids):
        return used | {c for i in ids for c in concepts[i]}

    return [("All 78 labs and the 3 projects", with_labs(concepts)),
            (f"Only the {len(dated) + len(wanted)} labs the projects lean on, and the 3 projects", with_labs(dated + wanted)),
            (f"Labs stop at the {len(dated)} planned by January 8, and the 3 projects", with_labs(dated)),
            ("The 3 projects alone, no labs", used)]


def skills_block(project, skills, labs):
    concepts = {l["id"]: l["concepts"].split("; ") for l in labs}
    dated, wanted, _ = lab_plan(skills, labs)
    out, stage, seen = [], None, set(dated)
    rows = [r for r in skills if r["project"] == project]
    for r in rows:
        if r["stage"] != stage:
            stage = r["stage"]
            a, _, b = r["weeks"].partition("-")
            n = int(b or a) - int(a) + 1
            out.append(f"- **{'Weeks ' + a + ' to ' + b if b else 'Week ' + a} ({n * HOURS_PER_WEEK} hours): {stage}**")
            need = []
            for s in (x for x in rows if x["stage"] == stage):
                need += [i for i in teaching(s["skill"], concepts) if i not in seen and i not in need]
            seen |= set(need)
            if need:
                out.append(f"  - Labs first: {', '.join(sorted(need, key=wanted.index))}")
        mark = "" if r["on_sheet"] == "yes" else " (not on the sheet)"
        out.append(f"  - {r['skill']}{mark}: {r['what_i_do_with_it']}")
    return out


def coverage_block(sheet, skills, labs):
    out = []
    for name, covered in scenarios(sheet, skills, labs):
        t = tally(sheet, covered)
        out.append(f"- **{name}:** {pct(t['Whole sheet'])} of the whole sheet ({t['Whole sheet'][0]} of {t['Whole sheet'][1]})")
        out.append("  - " + "; ".join(f"{g} {pct(t[g])} ({t[g][0]} of {t[g][1]})" for g in GROUPS[:3]))
    for p, name in PROJECTS.items():
        t = tally(sheet, {r["skill"] for r in skills if r["project"] == p})
        extra = len({r["skill"] for r in skills if r["project"] == p and r["on_sheet"] == "no"})
        out.append(f"- **{name} by itself:** {t['Whole sheet'][0]} sheet skills ({t['AI'][0]} AI, {t['Middle layer'][0]} middle layer, "
                   f"{t['Embedded'][0]} embedded), plus {extra} that are not on the sheet")
    everything = {c for l in labs for c in l["concepts"].split("; ")} | {r["skill"] for r in skills}
    missing = [t for t, g in sheet.items() if g != "Embedded" and t not in everything]
    out.append(f"- **AI and middle layer skills nothing covers:** {'; '.join(missing)}")
    return out


def labs_block(skills, labs):
    dated, wanted, rest = lab_plan(skills, labs)
    hours = lab_hours(wanted, labs), lab_hours(wanted + rest, labs)
    weeks = [-(-h // LAB_HOURS_PER_WEEK) for h in hours]
    return [f"- **Done by January 8** ({len(dated)} labs, dates in `OPERATING_PLAN.md`): {', '.join(dated)}",
            f"- **Next, in the order the projects need them** ({len(wanted)} labs, about {hours[0]:.0f} hours, done by {day(end_of_week(int(weeks[0])))} at {LAB_HOURS_PER_WEEK} hours a week): {', '.join(wanted)}",
            f"- **Then the rest** ({len(rest)} labs, all 78 done by {day(end_of_week(int(weeks[1])))}): {', '.join(rest)}"]


def refresh(text, blocks):
    for name, lines in blocks.items():
        pattern = rf"(<!-- {name}: tools/coverage.py writes this -->\n).*?(<!-- end {name} -->)"
        text, n = re.subn(pattern, lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), text, flags=re.S)
        if n != 1:
            sys.exit(f"{DOC}: expected one '{name}' block, found {n}")
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if CLASS_PROJECTS.md is out of date; write nothing")
    args = ap.parse_args()
    sheet, skills, labs = load()
    blocks = {f"skills {p}": skills_block(p, skills, labs) for p in PROJECTS}
    blocks["coverage"] = coverage_block(sheet, skills, labs)
    blocks["labs"] = labs_block(skills, labs)
    old = (ROOT / DOC).read_text()
    new = refresh(old, blocks)
    print("\n".join(blocks["coverage"] + [""] + blocks["labs"]))
    if args.check:
        sys.exit(f"{DOC} is out of date: run python tools/coverage.py" if new != old else 0)
    (ROOT / DOC).write_text(new)


if __name__ == "__main__":
    main()
