import os
from pathlib import Path

LINE = "You wedged a doorstop of sourdough into my sandwich-bread slot, then left to answer 'one email'; physics did the burning, I just held the evidence."
MAX_LEN = 160


def checked_line(line: str) -> str:
    """Validate the toaster's one-line excuse and return it unchanged.

    Explicit checks instead of asserts, so validation still runs when
    Python is invoked with -O (which strips assert statements), and a
    future wording tweak fails loudly instead of writing an over-long
    or multi-line entry.
    """
    if not line.strip():
        raise ValueError("excuse line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must stay on a single line")
    if len(line) > MAX_LEN:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_LEN}")
    return line


def main():
    line = checked_line(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
