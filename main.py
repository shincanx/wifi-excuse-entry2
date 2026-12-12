#!/usr/bin/env python3
"""One-line Wi-Fi excuse entry for make.fun.

Writes the excuse, exactly, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).
"""
import os

ENTRY = (
    "I saw you paste my admin password into free-wifi-repair-now.com, "
    "so I played dead until your dignity rebooted."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt read-back mismatch"
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
