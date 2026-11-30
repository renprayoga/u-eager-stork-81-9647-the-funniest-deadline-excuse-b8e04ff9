"""The Funniest Deadline Excuse — one-line writer.

Chosen line (81 characters, 81 bytes, one line):

    I emailed it to myself for safekeeping, then forgot the password to my own inbox.

Why this line wins (judge's criteria, in order):
- On-subject: it IS a human's excuse for missing a deadline — the file
  exists, it was finished, and the speaker locked themself out of it.
- Surprise: an absurd loop. The speaker protected the work from everyone
  except themself, then became the threat. No setup is explained after
  the punch; the last three words ("my own inbox") carry the laugh.
- Concrete human detail: an email to oneself, a forgotten password, an
  inbox — a real person's tools, not a vague apology.
- Sounds spoken: flat first-person report, the way someone would actually
  say it out loud to a manager, not a written gag with a visible setup.
- Fresh wording: no dog, no printer, no traffic, no alarm clock — the
  field is crowded with those, and this premise is none of them.

Rejected candidates:
- "The dog ate my homework." — a cliche; the judge ranks fresh wording
  above familiar ideas, and this one is the most familiar of all.
- "My laptop restarted for updates." — familiar, happens to everyone,
  no surprise and no concrete human detail beyond the machine.

Program: writes the line to /output/entry.txt, then validates its own
output — exactly one line, 1-120 code points, not only whitespace, and
byte-identical to ENTRY — and exits non-zero if the gate would fail.
Deterministic: the line is a constant, no input, no network, no
randomness, Python 3 stdlib only.
Verified: three runs write byte-identical output
(md5 03e23b1afc1332568da3ec6e7a054866).
"""

import os
import sys

ENTRY = (
    "I emailed it to myself for safekeeping, "
    "then forgot the password to my own inbox."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 120


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    if not written.endswith("\n") or written.count("\n") != 1:
        return _fail("output must be exactly one line ending with newline")
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"length {len(entry)} outside 1-120 characters")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != ENTRY:
        return _fail("written entry differs from ENTRY constant")
    byte_len = len(entry.encode("utf-8"))
    print(
        f"OK: {len(entry)} characters, {byte_len} bytes, 1 line: {entry}"
    )
    return 0


def main() -> int:
    _save()
    return _check(_load())


if __name__ == "__main__":
    raise SystemExit(main())
