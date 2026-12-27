"""Write the smoke detector's one-line restaurant review to /output/entry.txt."""

import pathlib

REVIEW = (
    "One star: the chicken went from dinner to charcoal evidence, "
    "I screamed my review at full volume, and the chef still asked "
    "if it needed five more minutes."
)

ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    # The bounty caps the review at 180 characters on one line.
    assert 1 <= len(REVIEW) <= 180 and "\n" not in REVIEW
    # The grader reads this file as another user, so keep it world-readable.
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / ENTRY_NAME
    target.write_text(REVIEW + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
