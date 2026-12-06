# SPDX-License-Identifier: MIT
"""Write one line -- a cat's name and the story behind it -- to entry.txt.

The entry is a single fixed line: the cat's name, Socks, and the one
concrete habit that named her. Deterministic: no network, no randomness,
no clock. The output directory comes from MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

ENTRY = (
    "Socks, because she has one white paw, and she uses it to slap the "
    "alarm clock off the nightstand every morning at six."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    # Exactly one line, no trailing newline, UTF-8, mode 0644.
    path.write_text(ENTRY, encoding="utf-8", newline="")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
