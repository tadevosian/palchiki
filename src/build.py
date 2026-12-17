"""Встраивает картинки и русскую озвучку в автономную и веб-версии игры.
Запуск: python3 src/build.py
"""
import base64
import json
import pathlib

root = pathlib.Path(__file__).resolve().parent
src = (root / "palchiki.src.html").read_text(encoding="utf-8")
imgs = {}
for p in sorted((root / "img").glob("*.webp")):
    imgs[p.stem] = "data:image/webp;base64," + base64.b64encode(p.read_bytes()).decode()
out = src.replace("/*IMAGES*/{}", json.dumps(imgs, separators=(",", ":")))
voice = (root / "voice.js").read_text(encoding="utf-8")
out = out.replace('<script src="voice.js"></script>', f'<script>\n{voice}</script>')
for dst in (root.parent / "docs" / "index.html", root.parent / "palchiki.html"):  # docs/ = the site (GitHub Pages); palchiki.html = single file to send
    dst.write_text(out, encoding="utf-8")
    print(f"{len(imgs)} images, {dst.stat().st_size/1e6:.1f} MB -> {dst}")
