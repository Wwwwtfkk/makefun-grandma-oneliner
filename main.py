"""Grandma's Funniest One-Liner entry: writes one line."""
from pathlib import Path

LINE = (
    "Honey, I liked your photo so much I printed it for the fridge, "
    "next to your cousin who calls."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    main()
