#!/usr/bin/env python3
"""Build the single-file C study app from src/ and content/*.json.

Writes:
  index.html          a complete page you can open directly in a browser
  dist/artifact.html  the same page without the document skeleton (for publishing as a claude.ai artifact)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"


def load(name, default):
    p = CONTENT / name
    if not p.exists():
        print(f"warning: {name} missing", file=sys.stderr)
        return default
    return json.loads(p.read_text())


# Past-paper practice: one JSON file per paper in content/practice/, shown in this order.
PAPER_ORDER = ["f23", "f22", "f19", "f18", "f17", "f16b", "f16", "f15", "f14"]
PAPER_NOTES = {}


def load_practice():
    papers, questions = [], []
    if not (CONTENT / "practice").is_dir():
        return {"papers": [], "questions": []}
    files = sorted((CONTENT / "practice").glob("*.json"),
                   key=lambda p: PAPER_ORDER.index(p.stem) if p.stem in PAPER_ORDER else 99)
    for p in files:
        d = json.loads(p.read_text())
        papers.append({"sourceId": d["sourceId"], "source": d["source"], "note": PAPER_NOTES.get(d["sourceId"], "")})
        for q in d["questions"]:
            questions.append(dict(q, sourceId=d["sourceId"]))
    return {"papers": papers, "questions": questions}


# The lesson files content/dayN.json are "Lesson N". plan.json says which lessons (or which of their topics)
# each calendar day covers, so a re-plan never touches the lessons and progress (stored by topic and item id) carries over.
LESSON_REF = re.compile(r"\bDay(s?) (?=\d)")


def lessonify(x):
    """Cross-references inside lessons say "Day 18"; on the new calendar they mean Lesson 18."""
    if isinstance(x, str):
        return LESSON_REF.sub(lambda m: "Lesson" + m.group(1) + " ", x)
    if isinstance(x, list):
        return [lessonify(v) for v in x]
    if isinstance(x, dict):
        return {k: (v if k in ("id", "topic") else lessonify(v)) for k, v in x.items()}
    return x


def build_days(plan):
    lessons = {int(p.stem[3:]): lessonify(json.loads(p.read_text())) for p in CONTENT.glob("day*.json")}
    topic_lesson = {t["id"]: n for n, d in lessons.items() for t in d["topics"]}
    labs = {int(p.stem[3:]) for p in (ROOT / "drills/days").glob("day*.sh")}
    days, last_day_of = [], {}
    for e in plan["days"]:
        if "lesson" in e:
            tids = [t["id"] for t in lessons[e["lesson"]]["topics"]]
        else:
            tids = e.get("topics", [])
        extra = e.get("extra", [])  # optional topics: listed on the day, but no cards, quiz or writing from them
        more = e.get("more", [])  # optional practice: listed like extras, and their writing goes after the day's own as "extra practice"
        extra = extra + [t for t in more if t not in extra]
        missing = [t for t in tids + extra if t not in topic_lesson]
        if missing:  # content still being written: build the rest of the plan without it
            print(f"warning: day {e['day']}: topics not written yet: {', '.join(missing)}", file=sys.stderr)
            tids = [t for t in tids if t in topic_lesson]
            extra = [t for t in extra if t in topic_lesson]
        if not tids:
            continue
        for t in tids + extra:
            last_day_of[topic_lesson[t]] = e["day"]
        src = [lessons[topic_lesson[t]] for t in tids]
        topics = [dict(next(x for x in lessons[topic_lesson[t]]["topics"] if x["id"] == t), lesson=topic_lesson[t],
                       **({"extra": True} if t in extra else {})) for t in tids + extra]
        want = set(tids)
        pick = lambda key: [x for d in {id(d): d for d in src}.values() for x in d.get(key, []) if x["topic"] in want]
        one = "lesson" in e
        write = pick("write")
        if more:
            write = [dict(w, core=True) for w in write] + [
                x for d in {id(lessons[topic_lesson[t]]): lessons[topic_lesson[t]] for t in more if t in topic_lesson}.values()
                for x in d.get("write", []) if x["topic"] in more]
        days.append({
            "day": e["day"],
            "title": lessons[e["lesson"]]["title"] if one else e["title"],
            "goal": lessons[e["lesson"]].get("goal", "") if one else e.get("goal", ""),
            "topics": topics, "flashcards": pick("flashcards"), "quiz": pick("quiz"), "write": write,
        })
    for d in days:  # a lesson's lab goes on the day its last topic is taught
        d["labs"] = sorted(n for n, day in last_day_of.items() if day == d["day"] and n in labs)
    return days


# Writing exercises from the final-review lessons, turned into practice questions for the exam drill.
DRILL_SETS = [
    ("x-friend", "Rebuilt: your friend's exam questions", ["c30-exam-a", "c30-exam-b"]),
    ("x-tpl", "Templates to write from memory", ["c30-tpl-memory", "c30-tpl-files"]),
    ("x-sprint", "Exam sprint sets", ["c29-structs", "c29-heap", "c29-strings", "c29-programs"]),
    ("x-review", "Final review sets", ["c28-r1", "c28-r2", "c28-r3", "c28-r4"]),
]


def drill_practice():
    writes = {}
    for p in CONTENT.glob("day*.json"):
        for w in json.loads(p.read_text()).get("write", []):
            writes.setdefault(w["topic"], []).append(w)
    papers, questions = [], []
    for sid, source, topics in DRILL_SETS:
        qs = []
        for t in topics:
            for w in writes.get(t, []):
                prompt = w["prompt"]
                if w.get("stage") == "faded" and w.get("starter"):
                    prompt += "\n\nFill in every `____` (the code is already in the answer box)."
                elif w.get("starter"):
                    prompt += "\n\nGiven:\n\n```c\n" + w["starter"] + "\n```"
                qs.append({"id": "x-" + w["id"], "source": source, "kind": "long", "marks": w["marks"],
                           "topics": [t], "prompt": prompt, "answer": "```c\n" + w["solution"] + "\n```",
                           "grading": " ".join("Watch for: " + x for x in w.get("pitfalls", [])),
                           "rubric": w.get("rubric", []), "variantOf": None, "sourceId": sid,
                           **({"starter": w["starter"]} if w.get("stage") == "faded" and w.get("starter") else {})})
        if qs:
            papers.append({"sourceId": sid, "source": source, "note": "extra examples", "drill": True})
            questions += qs
    return {"papers": papers, "questions": questions}


def main():
    plan = load("plan.json", {"days": []})
    days = build_days(plan)
    data = {
        "days": days,
        "mocks": load("mocks.json", {"exams": []}),
        "sheet": lessonify(load("cheatsheet.json", {"sections": []})),
        "practice": (lambda a, b: {"papers": a["papers"] + b["papers"], "questions": a["questions"] + b["questions"]})(
            lessonify(load_practice()), lessonify(drill_practice())),
        "plan": plan,
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    head = (ROOT / "src/head.html").read_text()
    css = (ROOT / "src/app.css").read_text()
    js = (ROOT / "src/app.js").read_text()
    body = (
        f"{head}<style>\n{css}</style>\n"
        '<div class="shell"><aside class="rail" id="rail"></aside><main class="main" id="main"></main></div>\n'
        f"<script>window.STUDY_DATA = {blob};</script>\n<script>\n{js}</script>\n"
    )
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist/artifact.html").write_text(body)
    full = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        f"</head>\n<body>\n{body}</body>\n</html>\n"
    )
    (ROOT / "index.html").write_text(full)
    n_items = sum(len(d.get("flashcards", [])) + len(d.get("quiz", [])) for d in days)
    print(f"built index.html ({len(full) // 1024} KB): {len(days)} days, {n_items} review items, "
          f"{len(data['mocks'].get('exams', []))} mock exams, {len(data['sheet'].get('sections', []))} sheet sections, "
          f"{len(data['practice']['questions'])} practice questions from {len(data['practice']['papers'])} papers")


if __name__ == "__main__":
    main()
