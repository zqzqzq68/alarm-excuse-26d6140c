"""Write the one-line excuse this entry is judged on.

The program harness runs this file with no network and reads
/output/entry.txt afterwards. The gate accepts UTF-8 text of
1 to 140 characters, so the line below is kept short, single,
and plain: a half-asleep excuse with one believable detail --
the dream in which the whole morning routine already happened,
which is exactly why the real alarm felt like a repeat request.
"""

import os

LINE = (
    "Sorry, I dreamed I'd already showered and commuted, "
    "so the alarm felt like being asked to do the morning twice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
