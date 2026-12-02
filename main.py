#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry program.

Writes one pitch line (180 characters) to /output/entry.txt.
The pitch sells a single numbered, hand-cut ice cube to a penguin
mixologist: scarcity + a concrete scene (the 9 p.m. martini) + a
concrete artifact punchline (Invoice No. 8814). It sidesteps the
snow, cold and fish jokes a hundred other lines will reach for.
"""
import hashlib
import os
import sys

ENTRY = "Forget the free stuff outside, sir — cube No. 47 of 50 is hand-cut, slow-melting, and turns your 9 p.m. martini into a first-class lounge. Invoice No. 8814, two dollars, cash only."


def main():
    # Gate validation: one line, 1-199 chars, no BOM, no edge whitespace.
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\ufeff" not in ENTRY, "entry contains BOM"
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    # Judge-brief guard: sidestep the snow / cold / fish cliches.
    lowered = ENTRY.lower()
    for cliche in ("snow", "cold", "fish", "freezing", "iceberg"):
        assert cliche not in lowered, f"entry uses cliche word: {cliche}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify byte-level: no BOM, exact match to ENTRY.
    with open(path, "rb") as f:
        data = f.read()
    assert not data.startswith(b"\xef\xbb\xbf"), "BOM in output"
    assert data == ENTRY.encode("utf-8"), "output does not match ENTRY"
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path}: {len(ENTRY)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
