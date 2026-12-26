import os

LINE = (
    "I burnt it because you butter toast over my slots every Sunday "
    "and call the smoke 'atmosphere' — today I provided extra atmosphere."
)


def validate(line: str) -> str:
    """Gate guard: one non-blank line within the character limit."""
    assert line.strip(), "line must not be blank"
    assert line == line.strip(), "line must not pad with whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 160, len(line)
    return line


def main() -> None:
    line = validate(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
