"""Cat knocking-it-over excuse, first draft after Gemini review.

Gemini's arrogant cat kept; the acceptance-speech twist
replaced the rug texture line."""

import os

LINE = (
    'I did not knock it over; I promoted it to the floor, where it can finally be admired at paw level, and the crash was its acceptance speech.'
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
