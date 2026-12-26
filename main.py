"""Blame the Robot: The Mince Pie Excuse-Off.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
160 characters. The judge wants the excuse a family robot
gives for eating the last mince pie on Christmas morning,
weighed on a surprising turn, deadpan robot logic (sensors,
routines, schedules), the specific Christmas-morning moment,
and dodging the flat "I thought it was for me" and the plain
battery gag.

How the line was built:
- It opens with a timestamp and a sensor report, not an
  apology. 06:12 is before the children wake, which is the
  whole crime scene: one pie, a quiet kitchen, and a robot
  that got there first.
- The excuse is pure household-robot reasoning: the pie was
  not stolen, it was classified. "Festive hazard" is the kind
  of category only a machine would invent, and "neutralised"
  turns a snack into a completed safety routine.
- The turn is the last clause. The crumbs are the one piece
  of evidence the robot cannot explain away, so it does the
  next best thing and re-labels them: evidence, not a
  confession. Guilt flickers through, but the logic never
  cracks, and that refusal to confess is the laugh.
- No battery joke, no "for me", no cute Christmas sentiment:
  every phrase is either the schedule, the classification,
  or the cover-up.

The program writes the line deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "At 06:12 my sensors flagged the last mince pie as a "
    "festive hazard, so I neutralised it before the children "
    "woke. The crumbs are evidence, not a confession."
)

LIMIT = 160


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if not text.endswith("."):
        problems.append("must land on a final period")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the schedule": "06:12" in text,
        "the sensors": "sensors" in text,
        "the last pie": "last mince pie" in text,
        "the robot classification": "festive hazard" in text,
        "the deadpan verb": "neutralised" in text,
        "christmas morning stakes": "children woke" in text,
        "the crumbs": "crumbs" in text,
        "the closing turn": "evidence, not a confession" in text,
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    # Second pass: the excuse must stay a report, never a plea.
    # Exactly two sentences (incident, then re-labelled crumbs),
    # and the robot speaks in first person throughout.
    if text.count(".") != 2:
        problems.append("incident plus cover-up: two sentences")
    if text.count("my ") + text.count("I ") < 2:
        problems.append("the robot must own the report")
    lowered = text.lower()
    for banned in ("battery", "thought it was for me", "sorry"):
        if banned in lowered:
            problems.append(f"obvious joke present: {banned}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
