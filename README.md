# RenoWiseIQ

Plan wisely. Renovate confidently.

This repository holds the marketing website for **renowiseiq.com**. The app itself
lives at https://app.renowiseiq.com (built in FlutterFlow, backend in `renowiseiq-db`).

- `site/` is the finished website: plain HTML and CSS, no build step. Netlify serves this folder.
- `website/build.py` holds all the page text and writes `site/`. Run `python3 website/build.py` after editing.
- `website/GO-LIVE.md` has the click-by-click steps to put the site live for free.
- `netlify.toml` tells Netlify to publish `site/` and sets security headers.

The site sets no cookies and loads nothing from third parties.
