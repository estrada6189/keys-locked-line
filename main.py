#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Your Keys Locked Themselves Inside'.

Writes the keys' one-sentence excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os
from pathlib import Path

LINE = (
    "You left me in the fruit bowl at 7:42 like a spare lemon, so I stayed "
    "for the quiet, and now your landlord collects his $85 lockout fee "
    "while the ice cream melts through your grocery bag."
)


def main() -> None:
    # Gate: UTF-8, 1-200 characters, one sentence only.
    assert 1 <= len(LINE) <= 200
    assert LINE.count(".") == 1 and LINE.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
