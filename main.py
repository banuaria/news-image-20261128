"""Entry for make.fun's "Sum up 28 November's world news in one image".

Copies the entry.png beside this file to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Standard library only, no network, and the same bytes on every run.

Outside the grader's container:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python main.py
"""
import os
import pathlib
import struct
import sys
import zlib

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB, the gate's limit
MAX_SIDE = 1024  # pixels, the gate's limit on width and on height


def check_png(data: bytes) -> tuple[int, int]:
    """Return (width, height) of a whole PNG within the gate's limits, or raise ValueError."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"{len(data)} bytes is over the {MAX_BYTES}-byte limit")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("the file does not start with the PNG signature")
    at, kinds, size = len(PNG_SIGNATURE), [], None
    while at < len(data):
        if at + 12 > len(data):
            raise ValueError("a chunk is cut short")
        (length,), kind = struct.unpack(">I", data[at:at + 4]), data[at + 4:at + 8]
        end = at + 12 + length
        if end > len(data):
            raise ValueError(f"chunk {kind!r} runs past the end of the file")
        (crc,) = struct.unpack(">I", data[end - 4:end])
        if zlib.crc32(data[at + 4:end - 4]) != crc:
            raise ValueError(f"chunk {kind!r} fails its checksum")
        if kind == b"IHDR":
            size = struct.unpack(">II", data[at + 8:at + 16])
        kinds.append(kind)
        at = end
    if size is None or kinds[0] != b"IHDR" or kinds[-1] != b"IEND" or b"IDAT" not in kinds:
        raise ValueError("the PNG needs IHDR first, image data, and IEND last")
    width, height = size
    if not (1 <= width <= MAX_SIDE and 1 <= height <= MAX_SIDE):
        raise ValueError(f"{width} by {height} pixels is outside 1 to {MAX_SIDE}")
    return width, height


def main() -> int:
    data = SOURCE.read_bytes()
    try:
        width, height = check_png(data)
    except ValueError as problem:
        print(f"main.py: entry.png refused: {problem}", file=sys.stderr)
        return 1
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote {out_dir / 'entry.png'}: {len(data)} bytes, {width} by {height} pixels")
    return 0


if __name__ == "__main__":
    sys.exit(main())
