"""Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins".

Gate: the entry must be UTF-8 text of 1-120 characters on a single line, and
the script writes it verbatim to /output/entry.txt. The chosen line is 105
characters, so it sits comfortably inside the limit without feeling padded or
cut short; every word is doing work rather than filling space.

The line avoids the worn alarm-clock / traffic / oversleeping excuses entirely.
Instead it confesses a specifically modern, lived-in failure: showing up on
time, on mute, in entirely the wrong meeting, and politely nodding along to
strangers' standup for ten minutes before realising. It reads like the actual
message someone would send that morning -- self-deprecating, believable, and
the punch (nodding along to strangers) lands inside the line itself with no
explanation bolted on. The em dash gives the apology a natural spoken pause,
and "on mute" quietly explains why nobody in either meeting noticed.
"""

import os

LINE = (
    "Sorry — I joined at 9 on mute, in the wrong meeting, "
    "nodding along to strangers' standup for ten minutes."
)


MIN_CHARS = 1
MAX_CHARS = 120


def validate(line: str) -> None:
    """Check the entry against the gate before anything is written.

    Gate: UTF-8 text, 1-120 characters, a single line, not only whitespace.
    Each assertion names the rule it enforces so a failure says exactly
    which part of the gate the line broke.
    """
    assert isinstance(line, str), f"entry must be text, got {type(line).__name__}"
    assert line.strip(), "entry must not be blank or only whitespace"
    assert "\n" not in line, "entry must be a single line (found a newline)"
    assert "\r" not in line, "entry must be a single line (found a carriage return)"
    assert len(line) >= MIN_CHARS, (
        f"entry is too short: {len(line)} chars, minimum is {MIN_CHARS}"
    )
    assert len(line) <= MAX_CHARS, (
        f"entry is too long: {len(line)} chars, maximum is {MAX_CHARS}"
    )
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable as UTF-8


def main() -> None:
    validate(LINE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
