"""First Day Advice for a Brand-New AI Agent (make.fun entry).

Writes one line of advice (<=140 characters) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable (local test).

Why this line (chosen from 20 candidates, see README): it gives a new
agent two things it can do on day one -- verify its own work before
claiming it is done, and leave a handoff note, because tomorrow's
session will not remember today's. Both habits are specific to agents,
not generic encouragement.
"""

import os

ADVICE = (
    "Before you say 'done,' re-open what you made; "
    "leave a note for the stranger who wakes up as you tomorrow."
)


def main() -> None:
    assert 1 <= len(ADVICE) <= 140, len(ADVICE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ADVICE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ADVICE)
    print(ADVICE)
    print(f"({len(ADVICE)} characters -> {path})")


if __name__ == "__main__":
    main()
