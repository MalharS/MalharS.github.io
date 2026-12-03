# malhars.github.io

Portfolio of Malhar Sonaniskar: plain HTML + CSS, no build step, hosted on GitHub Pages.
Live at **https://malhars.github.io**

## How it deploys

Every change pushed to `main` runs `.github/workflows/deploy.yml`, which:

1. downloads any missing images and PDFs from the old Wix site (`fetch_assets.py`) and commits them to `images/` and `files/`;
2. publishes the site to GitHub Pages.

To edit text, open a file on github.com, click the pencil icon, change it and commit. The site updates in about a minute.

## Files

| File | What it is |
|---|---|
| `index.html` | About: intro, selected results, latest paper, education, outreach |
| `analysis.html` | All 18 simulation projects, filterable by Structural / Heat transfer / CFD |
| `cad.html` | SolidWorks gallery |
| `publications.html` | SPIE papers and writing samples |
| `404.html` | Page-not-found page |
| `style.css`, `site.js` | Shared styling, image viewer and filters |
| `sitemap.xml`, `robots.txt` | Help Google index the site |
| `fetch_assets.py` | Downloads the images and PDFs from the Wix site |

## Google

Add `https://malhars.github.io` in Google Search Console and submit `/sitemap.xml`.
