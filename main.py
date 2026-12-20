"""Write the contest entry without a trailing newline."""

import os
from pathlib import Path


ENTRY = (
    "OopsShift writes funny 'I'm late' texts for your boss. Pick a tone. Copy: "
    '"My belt loop caught the door. My house made a counteroffer." '
    "Download OopsShift."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
