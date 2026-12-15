"""Entry for the make.fun bounty "Missed the 9 AM Call? Best One-Line Excuse Wins".

The line avoids the worn alarm-clock / traffic / oversleeping excuses entirely.
Instead it confesses a specifically modern, lived-in failure: showing up on
time, on mute, in entirely the wrong meeting, and politely nodding along to
strangers' standup for ten minutes before realising. It reads like the actual
message someone would send that morning -- self-deprecating, believable, and
the punch (nodding along to strangers) lands inside the line itself with no
explanation bolted on.
"""

import os

LINE = (
    "Sorry — I joined at 9 on mute, in the wrong meeting, "
    "nodding along to strangers' standup for ten minutes."
)


def main() -> None:
    # Gate: UTF-8 text, 1-120 characters, a single line, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 120, f"entry must be 1-120 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
