"""Cat knocking-it-over excuse, Astra-reviewed.

Astra cut the stacked clauses after the premise so the shelf
to floor reversal lands faster with a cleaner cat alibi."""

import os

LINE = (
    "I didn't knock it over; I relocated it to the only shelf with an unobstructed view of the floor."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
