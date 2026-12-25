"""One Percent, One Last Line.

Draft v1 (too long, too explanatory):
"I am at one percent battery now, so please tell my charger that I waited
for it all day, close all forty-seven of my open browser tabs with honor,
and remember to set your own alarm tomorrow morning because I will not be
there to wake you up."

Notes: the charger / tabs / alarm trio is everyday and specific, but v1
spells everything out. It needs compression: short clauses, a verb with
comic finality at the end, and the phone speaking like it is clocking
out of a job it never applied for.

Draft v2 (compressed):
"With my last 1%: tell the charger I waited, bury my 47 tabs, and set
your own alarm tomorrow — I am clocking out forever."
Better rhythm. Remaining polish: "waited" could carry more devotion
("waited faithfully"), and the dash before the punchline should be tight.

Final line applies that polish: "waited faithfully" for the charger,
"I'm" for a spoken last-breath voice, and a tight em dash so the
clocking-out punchline lands without a pause.
"""

import os

LINE = (
    "With my last 1%: tell the charger I waited faithfully, bury my 47 "
    "tabs, and set your own alarm tomorrow—I'm clocking out forever."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
