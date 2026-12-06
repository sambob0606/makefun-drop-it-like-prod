from pathlib import Path
import sys

LINE = (
    "I dropped production, but I kept it consistent: "
    "all 4.2 million rows are missing by exactly the same amount, which is all of them."
)


def main() -> int:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    if len(LINE) > 280:
        raise ValueError("entry line exceeds 280 characters")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
