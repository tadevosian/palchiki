"""Собирает один файл palchiki.html: встраивает картинки из src/img прямо в HTML.
Запуск: python3 src/build.py
"""
import base64, json, pathlib, re

root = pathlib.Path(__file__).resolve().parent
src = (root / "palchiki.src.html").read_text(encoding="utf-8")
used = set(re.findall(r"['\"]([a-z_]+)['\"]", src)) | set(re.findall(r"data-pics=\"([^\"]+)\"", src))
used = {w.split(":")[0] for s in used for w in s.split()}
imgs = {}
for p in sorted((root / "img").glob("*.png")):
    if p.stem in used:
        imgs[p.stem] = "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()
out = src.replace("/*IMAGES*/{}", json.dumps(imgs, separators=(",", ":")))
for dst in (root.parent / "docs" / "index.html", root.parent / "palchiki.html"):  # docs/ = the site (GitHub Pages); palchiki.html = single file to send
    dst.write_text(out, encoding="utf-8")
    print(f"{len(imgs)} images, {dst.stat().st_size/1e6:.1f} MB -> {dst}")
