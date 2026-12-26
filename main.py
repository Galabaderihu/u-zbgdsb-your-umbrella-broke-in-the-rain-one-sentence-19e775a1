"""Your umbrella broke in the rain: its funniest excuse.

The excuse follows the formula that keeps working in one-line
contests: a named owner (Gary), a hard time (8:14), a third person
who already benefited (Priya reached her 9 a.m. meeting dry under
the surviving half), and physical evidence left behind (the left
shoe still holding the puddle). One sentence, no metaphor-only
ending: the consequence has already happened.
"""

import os

LINE = (
    "Gary, a hundred drizzles I held; at 8:14 one gust folded my "
    "left rib, Priya reached her 9 a.m. meeting under my dry half, "
    "and your left shoe still holds the puddle."
)


def check(line: str) -> None:
    # The gate allows 1..200 characters on a single line.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    # Named owner, hard times, third person already dry.
    assert line.startswith("Gary,")
    assert "a hundred drizzles I held" in line
    assert "8:14" in line
    assert "Priya reached her 9 a.m. meeting" in line
    # Evidence, not an apology, closes the line.
    assert line.endswith("still holds the puddle.")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
