#!/usr/bin/env python3
"""Strip all metadata from PNG files in place.

Keeps only the chunks needed to draw the image (IHDR, PLTE, tRNS, IDAT, IEND)
plus sRGB, a 1-byte colour-space flag. Drops eXIf (EXIF), tEXt/zTXt/iTXt
(text and XMP), tIME, pHYs, iCCP and everything else. Pixel data is copied
byte-for-byte, so the image itself is unchanged.

Usage: python3 tools/strip-metadata.py images/*.png
       python3 tools/strip-metadata.py --check images/*.png   (exit 1 if any file has metadata)
"""
import struct
import sys

KEEP = {b"IHDR", b"PLTE", b"tRNS", b"IDAT", b"IEND", b"sRGB"}
SIG = b"\x89PNG\r\n\x1a\n"


def chunks(data):
    i = 8
    while i < len(data):
        (n,) = struct.unpack(">I", data[i : i + 4])
        yield data[i + 4 : i + 8], data[i : i + 12 + n]
        i += 12 + n


def main(argv):
    check = "--check" in argv
    files = [a for a in argv if a != "--check"]
    dirty = 0
    for f in files:
        data = open(f, "rb").read()
        if data[:8] != SIG:
            sys.exit(f"{f}: not a PNG; refusing to touch it")
        dropped = [t.decode("latin1") for t, _ in chunks(data) if t not in KEEP]
        if not dropped:
            print(f"clean     {f}")
            continue
        dirty += 1
        if check:
            print(f"METADATA  {f}: {', '.join(dropped)}")
            continue
        out = SIG + b"".join(raw for t, raw in chunks(data) if t in KEEP)
        open(f, "wb").write(out)
        print(f"stripped  {f}: {', '.join(dropped)}")
    if check and dirty:
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
