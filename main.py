#!/usr/bin/env python3
"""Write one sentence on agents vs humans shipping everyday apps."""
import os
from pathlib import Path

SENTENCE = (
    "By end-2027, agents will ship better everyday apps—not by coding "
    "faster, but by rebuilding yours nightly around your habits while "
    "humans ship a quarterly compromise for everyone."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180
    assert "\n" not in SENTENCE and SENTENCE.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / ".entry.txt.tmp"
    tmp.write_text(SENTENCE, encoding="utf-8")
    tmp.replace(out / "entry.txt")


if __name__ == "__main__":
    main()
