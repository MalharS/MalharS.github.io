"""Download the images and PDFs the pages use from the old Wix site.

Image names in the HTML are Wix media ids, so the list is read straight from the pages.
Run from this folder:  python3 fetch_assets.py   (safe to re-run; skips files already present)
"""
import pathlib, re, urllib.request

here = pathlib.Path(__file__).parent
WIX = "https://static.wixstatic.com/media/"
PDFS = {
    "files/ev-battery-thermal-management.pdf":
        "https://a56ac7ac-724c-47a3-b6da-cb13cdf506d5.filesusr.com/ugd/3c86d0_8601b26a7fa644a0b27e17595c59f53a.pdf",
    "files/blochs-theorem.pdf":
        "https://a56ac7ac-724c-47a3-b6da-cb13cdf506d5.filesusr.com/ugd/3c86d0_8affb818e5aa49f7b1ac916480e90295.pdf",
}

assets = dict(PDFS)
for page in here.glob("*.html"):
    for name in re.findall(r"images/([0-9a-f]{6}_[0-9a-f]+\.(?:jpe?g|png|gif))", page.read_text(encoding="utf-8")):
        stem, ext = name.rsplit(".", 1)
        # most Wix files are "<id>~mv2.<ext>"; video thumbnails end in "f000" with no "~mv2"
        url = WIX + (f"{stem}.{ext}" if stem.endswith("f000") else f"{stem}~mv2.{ext}")
        assets[f"images/{name}"] = url

ok = fail = 0
for rel, url in sorted(assets.items()):
    dest = here / rel
    if dest.exists() and dest.stat().st_size > 0:
        ok += 1
        continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            dest.write_bytes(r.read())
        ok += 1
        print("ok   ", rel)
    except Exception as ex:
        fail += 1
        print("FAIL ", rel, "-", ex)
print(f"\n{ok} downloaded or present, {fail} failed.")
