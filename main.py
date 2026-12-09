"""The funniest thing your phone would say, in the phone's own voice.

One line, spoken by the device itself: battery level, exact time, a
named app and person, and an ending reveal that it already acted.
Writes the entry to entry.txt in the make.fun output directory.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'm at 4%, it's 1:47am, and you've opened TikTok 63 times since "
    "dinner — so I texted your mom 'he's fine, just ignoring you,' "
    "muted Marcus, and set your alarm for 6:00am. You're welcome. "
    "Goodnight."
)
MAX_CHARS = 200


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.startswith("I'm at"):
        print("entry must speak in the phone's own voice", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        out_file.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
