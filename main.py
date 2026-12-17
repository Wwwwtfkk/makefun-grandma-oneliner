"""Grandma's Funniest One-Liner: one line to /output/entry.txt."""
import os

LINE = (
    "Honey, I liked your photo so much I printed it for the fridge, "
    "next to your cousin who calls."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
