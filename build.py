"""Builds the website into _site/ from content.py and analyses.py.

Run:  python3 build.py      then open _site/index.html in a browser.
GitHub Actions runs this on every push and publishes _site/ to https://malhars.github.io
"""
import html
import json
import pathlib
import shutil

from analyses import ANALYSES, CATS
from content import EMAIL, PHONE, PROFILES, PHOTO, PUBLICATIONS, WRITING, CAD, VOLUNTEER

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "_site"
SITE_URL = "https://malhars.github.io"
NAV = [("index", "About"), ("analysis", "Analysis"), ("cad", "CAD"), ("publications", "Publications")]
CATNAME = dict(CATS)
e = html.escape


def link(slug):
    """Relative link to a page; GitHub Pages serves analysis.html at /analysis too."""
    return f"{slug}.html"


def clean_url(slug):
    return SITE_URL + ("/" if slug == "index" else f"/{slug}")


def img_path(img):
    media_id, ext, _ = img
    return f"images/{media_id}.{ext}"


def ext_link(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{e(text)}</a>'


def profile_links():
    return "".join(f'<a href="{url}" rel="me noopener" target="_blank">{name}</a>' for name, url in PROFILES)


# ---------------------------------------------------------------- page shell
def page(slug, title, description, body):
    nav = "".join(f'<a href="{link(s)}"{" aria-current=page" if s == slug else ""}>{name}</a>' for s, name in NAV)
    full_title = "Malhar Sonaniskar · Mechanical Design Engineer" if slug == "index" else f"{title} · Malhar Sonaniskar"
    person = ""
    if slug == "index":
        person = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "Person", "name": "Malhar Sonaniskar",
            "jobTitle": "Mechanical Design Engineer", "url": SITE_URL, "email": EMAIL,
            "worksFor": {"@type": "Organization", "name": "Vera C. Rubin Observatory / NSF NOIRLab"},
            "alumniOf": ["Arizona State University", "Savitribai Phule Pune University"],
            "sameAs": [url for _, url in PROFILES]}) + "</script>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{clean_url(slug)}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
{person}
</head>
<body>
<header class="top">
  <a class="brand" href="{link('index')}">Malhar Sonaniskar</a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</header>
<div class="legend" aria-hidden="true"></div>
<main>
{body}
</main>
<footer class="foot">
  <div class="wrap fgrid">
    <div><p class="fname">Malhar Sonaniskar</p><p class="mute">Mechanical Design Engineer · Tucson, Arizona</p></div>
    <div class="contact"><a href="mailto:{EMAIL}">{EMAIL}</a><span class="mute">{PHONE}</span></div>
    <div class="links">{profile_links()}</div>
  </div>
</footer>
</body>
</html>
"""


# ---------------------------------------------------------------- pieces
def figure(imgs, cls="thumb"):
    """Main image (opens full size in a new tab) plus small links to any further images."""
    first = imgs[0]
    main = (f'<a class="{cls}" href="{img_path(first)}" target="_blank" title="Open full size">'
            f'<img src="{img_path(first)}" alt="{e(first[2])}" loading="lazy"></a>')
    if len(imgs) == 1:
        return main
    more = "".join(f'<a href="{img_path(i)}" target="_blank" title="{e(i[2])}">'
                   f'<img src="{img_path(i)}" alt="{e(i[2])}" loading="lazy"></a>' for i in imgs)
    return main + f'<div class="strip" aria-label="All images">{more}</div>'


def analysis_card(a):
    cats = " · ".join(CATNAME[c] for c in a["cats"])
    result = ""
    if a.get("result"):
        headline, label = a["result"]
        result = f'<div class="res"><strong>{e(headline)}</strong><span>{e(label)}</span></div>'
    specs = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in a["specs"])
    note = f'<p class="note">{e(a["notes"])}</p>' if a.get("notes") else ""
    extra = f'<p class="note">{ext_link(a["link"][1], a["link"][0] + " ↗")}</p>' if a.get("link") else ""
    return f"""<article class="an" id="{a['id']}" data-cats="{' '.join(a['cats'])}">
  {figure(a['imgs'])}
  <div class="anb">
    <p class="tool">{e(a['tool'])} <span>· {e(cats)}</span></p>
    <h3>{e(a['title'])}</h3>
    <p class="prob">{e(a['problem'])}</p>
    {result}
    <dl class="specs">{specs}</dl>
    {note}{extra}
  </div>
</article>"""


def count(cat):
    return sum(cat in a["cats"] for a in ANALYSES)


# ---------------------------------------------------------------- pages
def home():
    featured = [a for a in ANALYSES if a.get("result")][:3]
    tiles = "".join(f'<a class="tile" href="{link("analysis")}#{a["id"]}"><strong>{e(a["result"][0])}</strong>'
                    f'<span>{e(a["result"][1])}</span><em>{e(a["title"])} →</em></a>' for a in featured)
    discs = "".join(f'<a class="disc" href="{link("analysis")}#{c}"><span>{e(n)}</span><b>{count(c)}</b></a>' for c, n in CATS)
    authors, title, venue, doi, _ = PUBLICATIONS[0]
    outreach = ""
    for org, role, url, points, press in VOLUNTEER:
        name = ext_link(url, org) if url else e(org)
        items = "".join(f"<li>{e(p)}</li>" for p in points)
        news = f"<p>{ext_link(press[1], press[0] + ' ↗')}</p>" if press else ""
        outreach += f'<div><h3>{name}</h3><p class="mute">{e(role)}</p><ul>{items}</ul>{news}</div>'
    body = f"""<section class="hero wrap">
  <div class="htext">
    <p class="kicker">Mechanical Design Engineer · FEA &amp; thermal</p>
    <h1>Malhar Sonaniskar</h1>
    <p class="lede">Structural and thermal engineering for large telescope optics at the
    {ext_link("https://rubinobservatory.org/", "Vera C. Rubin Observatory")},
    {ext_link("https://noirlab.edu/public/", "NSF NOIRLab")}, Tucson. Focus: the M1M3 active mirror system.</p>
    <div class="cta"><a class="btn" href="{link('analysis')}">See analysis work</a><a class="btn ghost" href="mailto:{EMAIL}">Email me</a></div>
  </div>
  <img class="photo" src="{img_path(PHOTO)}" alt="Malhar Sonaniskar">
</section>

<section class="band alt">
  <div class="wrap">
    <h2 class="sec">Selected results</h2>
    <div class="tiles">{tiles}</div>
    <div class="discs">{discs}<a class="disc" href="{link('cad')}"><span>CAD models</span><b>{len(CAD)}</b></a></div>
  </div>
</section>

<section class="band"><div class="wrap two">
  <div>
    <h2 class="sec">Latest paper</h2>
    <p class="ptitle">{ext_link(doi, title)}</p>
    <p class="mute">{e(authors)} · {e(venue)}</p>
    <p><a href="{link('publications')}">All {len(PUBLICATIONS)} SPIE papers and writing samples →</a></p>
  </div>
  <div class="facts">
    <div><h3>Education</h3><p>MS Mechanical Engineering, Arizona State University<br>BE, Savitribai Phule Pune University</p></div>
    <div><h3>Tools</h3><p>NASTRAN/Femap · Ansys Mechanical &amp; Fluent · COMSOL · Abaqus · Thermal Desktop · SolidWorks · Creo · Python · MATLAB</p></div>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2 class="sec">Outreach</h2>
  <div class="vol">{outreach}</div>
</div></section>"""
    return page("index", "About", "Malhar Sonaniskar, Mechanical Design Engineer at Vera C. Rubin Observatory / "
                "NSF NOIRLab: FEA, thermal engineering and large telescope optics.", body)


def analysis():
    # Filters are plain links (#structural etc.); style.css hides non-matching cards with :target.
    targets = "".join(f'<span class="ft" id="{c}"></span>' for c, _ in CATS)
    chips = f'<a class="chip all" href="#all">All <b>{len(ANALYSES)}</b></a>' + "".join(
        f'<a class="chip" href="#{c}">{e(n)} <b>{count(c)}</b></a>' for c, n in CATS)
    cards = "".join(analysis_card(a) for a in ANALYSES)
    body = f"""<section class="band head"><div class="wrap">
  <h1>Analysis</h1>
  <p class="lede">Structural, thermal and CFD simulations: each with the problem, the setup and what it showed. Click an image to open it full size.</p>
</div></section>
<div class="filters">{targets}<div class="wrap scroll" aria-label="Filter by discipline">{chips}</div></div>
<section class="band"><div class="wrap grid">{cards}</div></section>"""
    return page("analysis", "Analysis", "Structural FEA, heat transfer and CFD projects in ANSYS, COMSOL, "
                "Abaqus and Thermal Desktop by Malhar Sonaniskar.", body)


def cad():
    grid = "".join(f'<figure class="cadc">{figure([i])}<figcaption>{e(i[2])}</figcaption></figure>' for i in CAD)
    body = f"""<section class="band head"><div class="wrap">
  <h1>CAD</h1>
  <p class="lede">SolidWorks models. Source files are free to download on {ext_link("https://grabcad.com/malhar.sonaniskar-3", "GrabCAD")}.</p>
</div></section>
<section class="band"><div class="wrap cadgrid">{grid}</div></section>"""
    return page("cad", "CAD", "SolidWorks CAD models by Malhar Sonaniskar.", body)


def publications():
    papers = "".join(f'<li class="pub{" me" if mine else ""}"><p class="ptitle">{ext_link(doi, t)}</p>'
                     f'<p class="mute">{e(a)} · {e(v)}</p></li>' for a, t, v, doi, mine in PUBLICATIONS)
    samples = "".join(f'<li class="pub"><p class="ptitle">{ext_link(path, t)} <span class="kind">{k} · PDF</span></p>'
                      f'<p class="mute">{e(d)}</p></li>' for t, k, d, path, _ in WRITING)
    body = f"""<section class="band head"><div class="wrap">
  <h1>Publications</h1>
  <p class="lede">SPIE proceedings from the Vera C. Rubin Observatory, and selected graduate writing.</p>
</div></section>
<section class="band"><div class="wrap narrow">
  <h2 class="sec">SPIE proceedings</h2><ol class="pubs">{papers}</ol>
  <h2 class="sec gap">Writing samples</h2><ul class="pubs plain">{samples}</ul>
</div></section>"""
    return page("publications", "Publications", "SPIE papers on the Vera C. Rubin Observatory M1M3 and M2 "
                "systems by Malhar Sonaniskar and colleagues.", body)


def not_found():
    body = (f'<section class="band head"><div class="wrap"><h1>Page not found</h1>'
            f'<p class="lede"><a href="{SITE_URL}/">Go to the home page</a></p></div></section>')
    # absolute stylesheet/icon paths so the 404 page also styles correctly on nested URLs
    return page("404", "Page not found", "Page not found.", body).replace(
        'href="style.css"', 'href="/style.css"').replace('href="favicon.svg"', 'href="/favicon.svg"')


# ---------------------------------------------------------------- build
def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    pages = {"index": home, "analysis": analysis, "cad": cad, "publications": publications, "404": not_found}
    for name, make in pages.items():
        (OUT / f"{name}.html").write_text(make(), encoding="utf-8")
    for f in ["style.css", "favicon.svg"]:
        shutil.copy(ROOT / f, OUT / f)
    for d in ["images", "files"]:
        if (ROOT / d).exists():
            shutil.copytree(ROOT / d, OUT / d)
    urls = "".join(f"<url><loc>{clean_url(s)}</loc></url>" for s, _ in NAV)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>'
                                     f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
