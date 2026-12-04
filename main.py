"""make.fun bounty: Sum up 3 December's world news in one image.

Deterministic, stdlib-only, no network.
Decodes the pre-rendered poster held in this repository
(entry.png.b64, base64 of entry.png) to /output/entry.png.
Both runs write the same bytes; output is mode 0644.
"""
import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png.b64")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        print("missing entry.png.b64 next to main.py", file=sys.stderr)
        return 1
    os.umask(0o022)
    with open(SRC, "r", encoding="ascii") as f:
        raw = base64.b64decode("".join(f.read().split()))
    os.makedirs(DST_DIR, exist_ok=True)
    os.chmod(DST_DIR, 0o755)
    with open(DST, "wb") as out:
        out.write(raw)
    os.chmod(DST, 0o644)
    print(f"wrote {DST} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
