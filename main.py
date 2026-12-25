"""Entry for 'One Line From Your Suitcase After the Trip'.

Writes the one-line entry to the contest output path. The line must stay a
single line of 1-160 characters, so it is validated before writing.
"""

from pathlib import Path

ENTRY = (
    "You unpack the souvenirs; I'll keep the sand, the salt, and the "
    "version of you who finally stopped checking the time."
)
MAX_CHARS = 160


def main() -> None:
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be a single line with no edge whitespace")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} characters")
    for out in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
