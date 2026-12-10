"""Write the funniest printer excuse, in one line, to /output/entry.txt.

The excuse is the printer's own revenge for six months without a please:
it waits until the 5 a.m. boarding pass to die. One line, no setup it does
not need.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

EXCUSE = "I waited six months for someone to say please, Gary — nobody did, so your boarding pass dies with me at 5 a.m."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
