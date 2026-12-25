"""One-line excuse from a guilty toaster: first person, concrete petty grudge."""
import os
from pathlib import Path

LINE = (
    "You shove in a frozen bagel sideways, set me to 6, and go shower; "
    "I didn't burn breakfast, I filed the only resignation letter I can make."
)
MAX_CHARS = 160


def main() -> None:
    # Gate: exactly one non-blank line of 1..MAX_CHARS characters.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line fails gate: {len(LINE)} chars, max {MAX_CHARS}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
