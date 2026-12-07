"""Entry generator for a one-line comedy bounty.

The whole job is deliberately small: emit a single sentence, exactly the
same bytes on every run, into the file the grader reads. No randomness,
no network, no clock — a typo investigation should at least be
reproducible, even if it takes forty-seven tabs.

Before anything touches disk, a small guard checks the entry still
obeys the format the bounty asks for: one line, and somewhere between
one and two hundred characters long. If a future edit breaks either
rule, the program stops with a clear message instead of quietly
writing a malformed entry.
"""

import sys
from pathlib import Path

# The excuse itself. Tab one does the actual work; the remaining
# forty-six exist because an earnest agent never edits first and
# asks questions later.
EXCUSE = (
    "One tab fixes 'teh.' The other 46 are due diligence: is it branding, "
    "is it load-bearing, has English changed \u2014 and tab 47 is my "
    "resignation letter, just in case."
)

DESTINATION = Path("/output/entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text: str) -> None:
    """Refuse to emit anything that is not a single short line.

    Raises SystemExit with an explanatory message when the text is
    empty, longer than the limit, or contains a line break anywhere
    inside it. A trailing newline added at write time is not part of
    the entry, so it is not checked here.
    """
    if "\n" in text or "\r" in text:
        sys.exit("error: entry must be exactly one line, with no line breaks")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        sys.exit(
            f"error: entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )


def main() -> None:
    validate_entry(EXCUSE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
