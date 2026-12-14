"""One Line, Real Laughs: Life With AI Assistants — entry writer.

Chosen line (125 characters, one line):
    My AI assistant turned my venting into action items, so now even
    my feelings have deadlines, owners, and a follow-up meeting.

Why this line wins (judge rubric order: recognisable assistant-life
moment, unexpected turn that lands on one reading, fresh angle, tight,
feels true):
- Recognisable: everyone who lives with an assistant has watched it
  convert a messy human moment into a tidy task list.
- Turn: the setup is emotional (venting); the punch reclassifies
  feelings as corporate work items, escalating deadlines -> owners ->
  follow-up meeting, each noun funnier than the last.
- Fresh: the crowded angles are hallucinations, "Certainly!", and
  robot-uprising politeness. Bureaucratised feelings is a different
  corner of assistant life.
- Tight: 125 of 140 characters, no word removable without losing a
  beat of the escalation.
- True: assistants really do answer feelings with plans.

Program: writes the line to /output/entry.txt and prints it, then
validates its own output — exactly one line, 1-140 characters, not
only whitespace — exiting non-zero if the gate would fail.
Deterministic: the line is a constant; no input, no network, no
randomness, Python 3 standard library only.
"""

import os
import sys

ENTRY = (
    "My AI assistant turned my venting into action items, so now even "
    "my feelings have deadlines, owners, and a follow-up meeting."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 140


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need {MIN_LEN}-{MAX_LEN})")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    # Revision pass: reject leading/trailing whitespace and require the
    # file to be exactly the entry plus one newline — a stray space or
    # blank second line would silently change the judged text.
    if entry != entry.strip():
        return _fail("entry has leading or trailing whitespace")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(ENTRY)
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
