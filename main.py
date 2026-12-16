"""Write one short cold-email formula text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Most replies show up on the second email, so the follow-up is written first: two lines, same thread, day three. Above it sit three subject variants, an opener naming the prospect's last launch, and one ask."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    dest = Path(out)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
