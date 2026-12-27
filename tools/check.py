"""Checks data/hackathons.json. The site goes live only if this passes.

Run it yourself with:  python3 tools/check.py
"""
import datetime as dt
import json
import pathlib
import sys

FILE = pathlib.Path(__file__).resolve().parent.parent / "data" / "hackathons.json"
FIELDS = ["id", "kind", "title", "org", "place", "venue", "mode", "who", "whoText", "start", "end", "opens",
          "deadline", "deadlineNote", "registration", "team", "fee", "freeToEnter", "prize", "note", "url",
          "source", "checked"]
ALLOWED = {
    "kind": ["Hackathon", "Datathon", "Game jam", "Idea contest"],
    "place": ["Dhaka", "Chattogram", "Khulna", "Rajshahi", "Sylhet", "Barishal", "Rangpur", "Mymensingh",
              "Online", "Nationwide"],
    "who": ["University", "School", "Adults", "Everyone"],
    "registration": ["open", "soon", "closed"],
}
MUST_FILL = ["id", "title", "org", "url", "source", "checked"]
problems = []


def date(value, where):
    try:
        return dt.date.fromisoformat(value)
    except (TypeError, ValueError):
        problems.append(f"{where}: '{value}' is not a real date written as YYYY-MM-DD")


try:
    data = json.loads(FILE.read_text(encoding="utf-8"))
except json.JSONDecodeError as e:
    sys.exit(f"The file is not valid JSON. Look near line {e.lineno}: {e.msg}. A missing comma or quote is the usual cause.")

if not isinstance(data, dict) or not isinstance(data.get("items"), list):
    sys.exit('The file must look like {"updated": "...", "items": [...]}')

updated = date(data.get("updated"), "updated")
if updated and updated > dt.date.today() + dt.timedelta(days=1):
    problems.append("updated: the date is in the future")
if len(data["items"]) < 5:
    problems.append("Fewer than 5 events are left. Was the list deleted by mistake?")

seen = set()
for n, item in enumerate(data["items"], 1):
    if not isinstance(item, dict):
        problems.append(f"Event {n}: not in the right format")
        continue
    name = item.get("id") or f"event {n}"
    missing = [f for f in FIELDS if f not in item]
    extra = [f for f in item if f not in FIELDS]
    if missing:
        problems.append(f"{name}: missing {', '.join(missing)}")
    if extra:
        problems.append(f"{name}: unknown field {', '.join(extra)}")
    for f in FIELDS:
        v = item.get(f, "")
        if f == "freeToEnter":
            if f in item and not isinstance(v, bool):
                problems.append(f"{name}: freeToEnter must be true or false, without quotes")
        elif not isinstance(v, str):
            problems.append(f"{name}: {f} must be text in quotes")
        elif "<" in v or ">" in v:
            problems.append(f"{name}: {f} contains < or >")
    for f in MUST_FILL:
        if f in item and not item[f]:
            problems.append(f"{name}: {f} is empty")
    for f, ok in ALLOWED.items():
        if f in item and item[f] not in ok:
            problems.append(f"{name}: {f} is '{item[f]}', but must be one of {', '.join(ok)}")
    for f in ("url", "source"):
        if not str(item.get(f, "")).startswith("https://"):
            problems.append(f"{name}: {f} must start with https://")
    dates = {f: date(item[f], f"{name}, {f}") for f in ("start", "end", "opens", "deadline", "checked") if item.get(f)}
    if dates.get("start") and dates.get("end") and dates["end"] < dates["start"]:
        problems.append(f"{name}: it ends before it starts")
    if name in seen:
        problems.append(f"{name}: this id is used twice")
    seen.add(name)

if problems:
    print("The update was stopped. Please fix:")
    print("\n".join("  - " + p for p in problems))
    sys.exit(1)
print(f"All good: {len(data['items'])} events, last updated {data['updated']}.")
