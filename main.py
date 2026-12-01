"""Write a one-line 1-star review of Planet Earth to the output file."""

# The grader mounts this repo read-only, so output must never be written under the repo
# directory; if writing to OUTPUT_PATH (/output/entry.txt) fails, fall back to a temp dir.

import os
import tempfile
from pathlib import Path

REVIEW = (
    "Gorgeous planet, awful terms: the free trial ends at 18, "
    "rent auto-renews until you die, and the landlord won't remove the mosquitoes. 1/5"
)


def write_entry(text: str) -> Path:
    """Validate and write the single-line review to OUTPUT_PATH or /output/entry.txt."""
    assert 1 <= len(text) <= 159, f"Review length {len(text)} must be 1..159"
    assert text.strip(), "Review must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "Review must be a single line"

    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        fallback = Path(tempfile.mkdtemp(prefix="planet_earth_")) / "entry.txt"
        fallback.write_text(text + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    write_entry(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
