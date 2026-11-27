"""Copy the 27 November 2026 world-news front page to the output dir.

The image is drawn by render.py and stored beside this file as
entry.png. This program only validates it (a PNG of at most 1 MiB,
exactly 1024 by 1024 pixels) and copies it to /output/entry.png, so
two runs write the same bytes.
"""
import hashlib
import os
import shutil
import struct

MAX_BYTES = 1048576
SIZE = (1024, 1024)


def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_complete(path):
    """Walk the PNG chunks and confirm the file ends with IEND."""
    with open(path, "rb") as handle:
        data = handle.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    pos = 8
    while pos + 12 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        pos += 12 + length
        if kind == b"IEND":
            assert pos == len(data), "bytes after IEND in entry.png"
            return
    raise AssertionError("entry.png has no IEND chunk")


def digest(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    size = os.path.getsize(source)
    assert size <= MAX_BYTES, "entry.png is %d bytes, over the 1 MiB cap" % size
    width, height = png_size(source)
    assert (width, height) == SIZE, "entry.png is %dx%d, not 1024x1024" % (
        width, height)
    png_complete(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    assert digest(source) == digest(dest), "copied entry.png differs from source"
    print("copied", source, "->", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    main()
