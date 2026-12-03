"""Downloads any images and PDFs listed in content.py / analyses.py that are missing locally.

They come from the old Wix site. Run:  python3 fetch_assets.py   (safe to re-run)
"""
import pathlib
import urllib.request

from analyses import ANALYSES
from content import PHOTO, CAD, WRITING, VOLUNTEER

ROOT = pathlib.Path(__file__).parent
WIX = "https://static.wixstatic.com/media/"


def wix_url(media_id, ext):
    # most Wix files are "<id>~mv2.<ext>"; video thumbnails end in "f000" and have no "~mv2"
    return WIX + (f"{media_id}.{ext}" if media_id.endswith("f000") else f"{media_id}~mv2.{ext}")


assets = {f"images/{PHOTO[0]}.{PHOTO[1]}": wix_url(PHOTO[0], PHOTO[1])}
for img in [i for a in ANALYSES for i in a["imgs"]] + CAD + [v["img"] for v in VOLUNTEER if v["img"]]:
    assets[f"images/{img[0]}.{img[1]}"] = wix_url(img[0], img[1])
for _, _, _, path, url in WRITING:
    assets[path] = url

ok = failed = 0
for rel, url in sorted(assets.items()):
    dest = ROOT / rel
    if dest.exists() and dest.stat().st_size > 0:
        ok += 1
        continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            dest.write_bytes(response.read())
        ok += 1
        print("ok    ", rel)
    except Exception as err:
        failed += 1
        print("FAILED", rel, "-", err)
print(f"\n{ok} present or downloaded, {failed} failed")
