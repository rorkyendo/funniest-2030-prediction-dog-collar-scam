#!/usr/bin/env python3
"""Write a one-line 2030 prediction to the entry output file."""

import os
import sys

TEXT = (
    "In 2030, my dog's collar will translate his barks, track his walks, "
    "and expose his three-year scam: breakfast at both neighbors' houses."
)


def main() -> None:
    assert len(TEXT) == 136, f"entry length {len(TEXT)} != 136"
    assert 1 <= len(TEXT) <= 160, f"entry length {len(TEXT)} outside 1-160"
    assert TEXT.strip(), "entry must not be only whitespace"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.path.isdir("/output"):
        out = "/output/entry.txt"
    else:
        out = "./entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
