"""Render design/entry.html to PNG with headless Chrome and make a 300-pixel preview.

Usage: python design/render.py [variant ...]      variants: 9, 10, 12 (default: all three)
Writes design/build/v<variant>.png and design/build/v<variant>-300.png. Needs Chrome and Pillow;
neither is needed by main.py, which only copies the finished entry.png.
"""
import pathlib
import subprocess
import sys

from PIL import Image

CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe"
HERE = pathlib.Path(__file__).resolve().parent
BUILD = HERE / "build"


def render(variant: str) -> pathlib.Path:
    BUILD.mkdir(exist_ok=True)
    shot = BUILD / f"v{variant}.png"
    url = (HERE / "entry.html").as_uri() + f"?v={variant}"
    subprocess.run(
        [CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
         "--window-size=1024,1024", f"--screenshot={shot}", url],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120,
    )
    with Image.open(shot) as full:
        full = full.convert("RGB")
        if full.size != (1024, 1024):
            raise SystemExit(f"{shot.name}: {full.size}, expected 1024 by 1024")
        full.save(shot, optimize=True)
        full.resize((300, 300), Image.LANCZOS).save(BUILD / f"v{variant}-300.png")
    print(f"{shot.name}: {shot.stat().st_size} bytes")
    return shot


if __name__ == "__main__":
    for v in sys.argv[1:] or ["9", "10", "12"]:
        render(v)
