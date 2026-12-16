"""The Printer's Defence: one first-person excuse, written to /output/entry.txt.

Angle chosen after brainstorming several printer excuses (lonely printer
seeking attention, cyan improvisation, sit-in protest): the strongest was
the printer as reluctant accomplice, stopping a file named FINAL_v7 from
embarrassing them both, five minutes before the deadline.
"""

import os

LINE = (
    "I didn't jam five minutes before the deadline. "
    "I stopped FINAL_v7 before it embarrassed us both."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
