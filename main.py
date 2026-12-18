"""Fridge at Midnight entry, first draft after team review.

Nemotron flagged this as the best odds of the day (fresh bounty, five
paid places), so the line keeps one exact scene: demanding money from
the fridge, then apologising to the rice. One sentence, under 280.
"""

import os

LINE = (
    "At midnight I open the fridge like it owes me money, "
    "then apologise to the leftover rice for waking it up again."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
