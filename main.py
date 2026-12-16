"""Kevin the Roomba, First Day Forever — one-line entry for make.fun bounty u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260.

The winning line was picked from six candidates (see ../candidates.md):
it front-loads a proper noun, an exact number/time and a named
human or object, then lands a specific twist in the final clause.
Cap is 200 characters, single line; entry.txt is the only output.
"""

import os
from pathlib import Path

ENTRY = (
    "My Roomba Kevin has mapped our flat 300 times and still gets stuck under the same IKEA KLIPPAN sofa every Tuesday like it's his first day on the job."
)
MAX_CHARS = 200


def main() -> None:
    """Write the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap {MAX_CHARS}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
