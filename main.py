"""Write the contest entry without a trailing newline."""

import os
from pathlib import Path


ENTRY = (
    "OopsShift writes funny late-to-work excuses you can text in seconds. "
    "Pick a mishap, set the tone and copy your line: "
    '"My robot vacuum ate my shoelace. I\'m on my third lap of the kitchen." '
    "Download OopsShift."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
