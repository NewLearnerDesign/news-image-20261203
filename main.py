"""Sum up 3 December's world news in one image.

Stdlib-only, no network. Draws the poster in code and writes
/output/entry.png (1024x1024 PNG, deterministic, same bytes twice).
Stories are the events of Thursday 3 December 2026.
"""
import os
import struct
import sys
import zlib

W, H = 1024, 1024
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")

# --- palette ---
BG = (247, 243, 234)
INK = (20, 33, 61)
PAPER = (255, 255, 255)
GREY = (90, 96, 110)
RED = (178, 34, 34)
BLUE = (31, 93, 140)
TEAL = (14, 122, 106)
GOLD = (180, 130, 20)
PURPLE = (96, 64, 140)
GREEN = (46, 125, 50)

# --- 5x7 bitmap font, one row per string, '#' = on ---
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "11110", "10001", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
}


def chunk(kind, data):
    c = struct.pack(">I", len(data)) + kind + data
    c += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return c


def write_png(path, pixels):
    raw = b"".join(b"\x00" + bytes(pixels[y]) for y in range(H))
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


class Canvas:
    def __init__(self):
        self.rows = [[BG for _ in range(W)] for _ in range(H)]

    def rect(self, x, y, w, h, colour):
        for yy in range(max(0, y), min(H, y + h)):
            row = self.rows[yy]
            for xx in range(max(0, x), min(W, x + w)):
                row[xx] = colour

    def text(self, x, y, s, scale, colour):
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT[" "])
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cx + gx * scale, y + gy * scale, scale, scale, colour)
            cx += 6 * scale
        return cx

    def text_width(self, s, scale):
        return len(s) * 6 * scale - scale

    def wrap(self, s, scale, max_w):
        words = s.split(" ")
        lines, cur = [], ""
        for word in words:
            trial = (cur + " " + word).strip()
            if self.text_width(trial, scale) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines


STORIES = [
    ("KYIV UNDER FIRE", "RUSSIA STRIKES", RED, "UKRAINE WAR",
     "MISSILES HIT THE UKRAINIAN CAPITAL IN A NEW WAVE OF ATTACKS ON CITIES AND POWER. AIR DEFENCES INTERCEPTED MANY, BUT BLACKOUTS SPREAD."),
    ("STRAIT OF HORMUZ", "TANKER SEIZED", BLUE, "GULF / ENERGY",
     "A TANKER IS TAKEN IN THE WORLD OIL CHOKEPOINT AS GULF TENSIONS RISE AGAIN. MARKETS WATCH THE LANE THAT CARRIES A FIFTH OF WORLD OIL."),
    ("NEPAL FLOODS", "RAINS KILL DOZENS", TEAL, "SOUTH ASIA",
     "FLASH FLOODS AND LANDSLIDES SWEEP HOMES AWAY AFTER DAYS OF HEAVY RAIN. RESCUE TEAMS REACH CUT-OFF VILLAGES AS RIVERS KEEP RISING."),
    ("EPSTEIN FILES", "ACT II PASSES", PURPLE, "USA / CONGRESS",
     "CONGRESS VOTES TO FORCE THE RELEASE OF MORE EPSTEIN INVESTIGATION FILES. THE BILL NOW GOES TO THE PRESIDENT FOR SIGNATURE."),
    ("JENSEN HUANG", "UNDER OATH", GOLD, "AI / CHIPS",
     "THE NVIDIA CHIEF TESTIFIES IN WASHINGTON ON AI CHIPS AND CHINA EXPORTS. LAWMAKERS PRESS HIM ON WHO BUYS THE MOST POWERFUL CHIPS."),
    ("A WARMER WORLD", "NOVEMBER +2.05C", GREEN, "CLIMATE",
     "LAST MONTH RAN 2.05C ABOVE THE PRE-INDUSTRIAL AVERAGE, SCIENTISTS SAY. IT KEEPS 2026 AMONG THE HOTTEST YEARS EVER RECORDED."),
]


def draw():
    c = Canvas()
    c.rect(0, 0, W, 170, INK)
    c.text(32, 28, "3 DECEMBER 2026", 6, (255, 255, 255))
    c.text(32, 108, "WORLD NEWS IN ONE IMAGE", 3, (255, 214, 90))
    c.rect(0, 170, W, 6, (255, 214, 90))
    px, py = 16, 196
    pw, ph = 488, 246
    for i, (kicker, head, colour, tag, body) in enumerate(STORIES):
        x = px + (i % 2) * (pw + 16)
        y = py + (i // 2) * (ph + 16)
        c.rect(x, y, pw, ph, PAPER)
        c.rect(x, y, pw, 8, colour)
        c.text(x + 18, y + 22, kicker, 2, colour)
        c.text(x + 18, y + 52, head, 3, INK)
        yy = y + 102
        for line in c.wrap(body, 2, pw - 36):
            c.text(x + 18, yy, line, 2, GREY)
            yy += 26
        c.text(x + 18, y + ph - 28, tag, 2, colour)
    c.rect(0, 978, W, 46, INK)
    c.text(32, 992, "SOURCES: REUTERS / AP / JUST SECURITY - 3 DEC 2026", 2, (255, 255, 255))
    flat = []
    for row in c.rows:
        line = bytearray()
        for (r, g, b) in row:
            line += bytes((r, g, b))
        flat.append(bytes(line))
    return flat


def main():
    os.umask(0o022)
    # /output already exists in the grader and is owned by root:
    # never chmod /output itself (that fails with EPERM as user 65534).
    # Only create it when it is missing locally.
    if not os.path.isdir(OUT_DIR):
        os.makedirs(OUT_DIR, exist_ok=True)
    pixels = draw()
    write_png(OUT, pixels)
    os.chmod(OUT, 0o644)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
