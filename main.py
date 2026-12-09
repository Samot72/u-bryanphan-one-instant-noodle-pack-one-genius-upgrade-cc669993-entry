#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence describing the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Crack a jammy 6-minute egg over the noodles so its golden yolk melts "
    "into the broth, turning a cheap packet into a silky, restaurant-rich bowl."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    if not (1 <= len(ENTRY) <= 180):
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate needs 1-180")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
