"""Entry generator for a one-line comedy bounty.

The whole job is deliberately small: emit a single sentence, exactly the
same bytes on every run, into the file the grader reads. No randomness,
no network, no clock — a typo investigation should at least be
reproducible, even if it takes forty-seven tabs.
"""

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


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
