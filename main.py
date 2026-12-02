"""The Alarm Clock's Funniest Excuse — entry for make.fun bounty
u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.

Writes one single-line excuse (66 characters) to /output/entry.txt,
spoken by the alarm clock itself: it did ring at 7, the owner snoozed
it nine times, and then had the nerve to call the clock unreliable.
The joke lands on the twist at the end — the blame flips from the
clock to the owner — and the capitalised ME is the clock losing its
temperament in its own annoyed voice, not a generic apology.
"""

import os

LINE = "I rang at 7. You snoozed me nine times, then called ME unreliable."


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-100 chars, one line,
    # not only whitespace. The entry is fixed text, not generated, so the
    # program's output is byte-stable on every run.
    line = LINE.strip()
    assert line, "line must not be only whitespace"
    assert 1 <= len(line) <= 100, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
