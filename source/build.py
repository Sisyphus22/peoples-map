"""Builds index.html (the finished map) from the pieces in this folder.

Run from the project's top folder:   python source/build.py
"""
from pathlib import Path

here = Path(__file__).resolve().parent
page = (here / "page.html").read_text(encoding="utf-8")
data = (here / "data.js").read_text(encoding="utf-8")
land = (here / "land.json").read_text(encoding="utf-8")

out = page.replace("/*DATA*/", data).replace("__LAND__", land)
(here.parent / "index.html").write_text(out, encoding="utf-8")
print("Built index.html,", len(out), "characters")
