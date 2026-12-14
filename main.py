import os

LINE = (
    "Sorry, I dreamed I got up, showered, and commuted "
    "\u2014 my brain clocked me in, so my body took comp time."
)


def validate(line: str) -> str:
    """Guard the entry format: exactly one non-empty line, within bounds."""
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry length out of bounds: {len(line)}"
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
