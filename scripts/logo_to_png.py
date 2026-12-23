#!/usr/bin/env python3
"""Turn a logo (SVG, WebP, anything a browser opens) into a clean PNG on white, for use as a reference image.

  python3 logo_to_png.py logo.svg logo.png               white background
  python3 logo_to_png.py logo-white.svg logo.png 111827   a white logo needs a dark background: give its hex colour
"""
import subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
from make_posters import browser, data

if len(sys.argv) not in (3, 4): sys.exit(__doc__)
src, out, bg = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), (sys.argv[3] if len(sys.argv) == 4 else "ffffff").lstrip("#")
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
    page = Path(d) / "p.html"
    page.write_text(f'<!DOCTYPE html><style>body{{margin:0;width:1024px;height:1024px;display:grid;place-items:center;background:#{bg}}}img{{width:800px;height:800px;object-fit:contain}}</style><img src="{data(src)}">', encoding="utf-8")
    subprocess.run([browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={d}/u", "--window-size=1024,1024", f"--screenshot={out}", page.as_uri()], capture_output=True, timeout=90)
print(out) if out.is_file() else sys.exit("The browser made no picture.")
