# malhars.github.io

Portfolio of Malhar Sonaniskar, Mechanical Design Engineer. Live at **https://malhars.github.io**

The site is generated with Python. Content lives in plain Python data files, and
`build.py` turns it into static web pages (HTML) styled by one CSS file. No JavaScript.
Built with help from Claude.

## Files

| File | What it is |
|---|---|
| `content.py` | Contact details, profile links, publications, writing samples, CAD models, outreach |
| `analyses.py` | All simulation projects: problem, setup, key result and images for each |
| `build.py` | Generates the website into `_site/` |
| `fetch_assets.py` | Downloads any missing images/PDFs (originally hosted on Wix) |
| `style.css` | Page styling |
| `images/`, `files/` | Result images, CAD renders, PDFs |
| `.github/workflows/deploy.yml` | Runs the two scripts above on every push and publishes to GitHub Pages |

## Updating the site

1. Edit `content.py` or `analyses.py` (on github.com: open the file, pencil icon, commit).
   To add a project, copy an existing `dict(...)` entry in `analyses.py` and change it.
2. New images go in `images/`; reference them as `("file_name_without_extension", "jpg", "Caption")`.
3. The site rebuilds and goes live about a minute after the commit.

To preview locally: `python3 build.py`, then open `_site/index.html`.
