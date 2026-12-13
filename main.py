#!/usr/bin/env python3
"""One line to your boss you'd never send: the human mute button."""

LINE = (
    "You interrupted me 14 times in our 30-minute meeting, then wrote "
    "'needs to speak up more' in my review; congratulations, you're a "
    "mute button with signing authority."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged if it passes the one-line gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit is {MAX_CHARS}")
    return line


def main() -> None:
    """Write the validated line to the harness output path."""
    import os

    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"characters: {len(line)}")


if __name__ == "__main__":
    main()
