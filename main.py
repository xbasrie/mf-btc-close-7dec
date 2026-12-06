"""Entry for the make.fun bounty "Bitcoin Closing Price on 7 December".

The program writes a single short text to ``entry.txt`` inside the output
directory: one exact Bitcoin price call in USD for the Binance BTC/USDT
daily close on 7 December 2026, plus one sentence of concrete reasoning
naming the level and the flow behind that number.

The call itself: Bitcoin has just crashed from near $59,000 to a
$40,833 dip low on 5 December and is hovering near $44,000, so the
close is placed a little above the current hover — buyers defending
that dip low force shorts to cover, but the bounce runs out of fuel
before it can push much higher.
"""

import os
from pathlib import Path

# One sentence, one exact price call, one named level behind it.
ENTRY = (
    "Bitcoin closes 7 December at $44,217 because buyers defending "
    "the $40,833 dip low force shorts to cover, yet the bounce stalls "
    "as sellers reload into strength."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-240")

    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # Mode 0644 on the file itself only: never chmod the output
    # directory, which fails with EPERM in the grading sandbox.
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
