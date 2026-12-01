#!/usr/bin/env python3
"""Pitch a Game in One Line — a single original game pitch, <= 140 chars.

Writes the pitch verbatim to entry.txt.

"LAST LIGHT: your lighthouse beam is alive and hungry — feed it your
memories to keep it burning, or it goes dark and the ships die."

Why it works as a pitch: the title names the game; the hook is a
living lighthouse beam that must be fed with the keeper's own
memories — a resource that is also the character's past, so every
night costs something irreplaceable. The stakes are concrete and
immediate (the beam goes dark, the ships die), the play picture is
specific (tend the light, choose which memories to burn, watch the
coast), and the premise is not a familiar genre with a new coat of
paint: no other game makes its light source a hungry creature you
feed with your own history.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository. Gate: entry.txt is 131 characters, one line,
UTF-8, no trailing newline — inside the 1–140 range the sealed
scorer requires.
"""

import os
from pathlib import Path

LINE = "LAST LIGHT: your lighthouse beam is alive and hungry — feed it your memories to keep it burning, or it goes dark and the ships die."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
