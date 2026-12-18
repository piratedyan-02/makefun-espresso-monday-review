#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Espresso Machine's Honest Review of Monday" (https://make.fun/bounty/u-bryanphan-the-espresso-machine-s-honest-review-of-c3c27713).

Writes a single fixed line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Deterministic: same bytes
on every run, no network.
"""

import os
from pathlib import Path

LINE = 'Five stars for Monday: it keeps me employed, humbled, and one oat latte away from writing my resignation in foam.'


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
