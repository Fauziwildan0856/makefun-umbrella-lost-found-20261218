"""Write the one-line umbrella excuse entry for the make.fun bounty.

The entry is spoken in the umbrella's own voice: it is sitting in
lost-and-found as "Item 14", and its excuse for vanishing in the rain
is that its owner walked past it twice and replaced it with a cheap
$4 umbrella instead.

The program writes the exact entry text to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(falling back to ``/output``), then reads the file back and verifies
that what landed on disk matches the entry exactly, is between 1 and
280 characters, contains no newline or carriage return, and still
carries the key artifacts of the premise.
"""

import os
from pathlib import Path

ENTRY = (
    'Item 14 in lost-and-found says "black umbrella, one bent rib" '
    "— that's me. I didn't vanish; you called me \"the good one,\" "
    "walked past me twice, and replaced me with the $4 one."
)


def main() -> None:
    """Write ENTRY to entry.txt and verify the written file."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 280, "entry must be 1-280 characters"
    assert "\n" not in written, "entry must be a single line (no newline)"
    assert "\r" not in written, "entry must not contain a carriage return"
    for artifact in (
        "Item 14",
        "bent rib",
        "the good one",
        "walked past me twice",
        "$4",
    ):
        assert artifact in written, f"missing key artifact: {artifact}"


if __name__ == "__main__":
    main()
