"""Render design/entry.html to PNG with headless Chrome and make a 300-pixel preview.

Usage: python design/render.py [--entry]
Writes design/build/entry.png and design/build/entry-300.png; with --entry it also copies the
full-size render to entry.png at the repository root, the file main.py ships.
Needs Chrome and Pillow; neither is needed by main.py, which only copies the finished entry.png.
"""
import pathlib
import shutil
import subprocess
import sys

from PIL import Image

CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe"
HERE = pathlib.Path(__file__).resolve().parent
BUILD = HERE / "build"
SIDE = 1024
MAX_BYTES = 1048576


def render() -> pathlib.Path:
    BUILD.mkdir(exist_ok=True)
    shot = BUILD / "entry.png"
    subprocess.run(
        [CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
         f"--window-size={SIDE},{SIDE}", f"--screenshot={shot}", (HERE / "entry.html").as_uri()],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120,
    )
    with Image.open(shot) as full:
        full = full.convert("RGB")
        if full.size != (SIDE, SIDE):
            raise SystemExit(f"{shot.name}: {full.size}, expected {SIDE} by {SIDE}")
        full.save(shot, optimize=True)
        full.resize((300, 300), Image.LANCZOS).save(BUILD / "entry-300.png")
    size = shot.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"{shot.name}: {size} bytes is over the {MAX_BYTES}-byte limit")
    print(f"{shot.name}: {size} bytes, {SIDE} by {SIDE}")
    return shot


if __name__ == "__main__":
    out = render()
    if "--entry" in sys.argv[1:]:
        shutil.copyfile(out, HERE.parent / "entry.png")
        print("copied to entry.png")
