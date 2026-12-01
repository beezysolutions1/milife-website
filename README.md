# Milife Medicity website

Static bilingual (English / Arabic) website for Milife Medicity, Kottakkal, Kerala.

## Structure
- `index.html` — English homepage (the master template). `ar.html` and every other page are generated from it.
- `*-ar.html` — Arabic (RTL) versions of each page.
- `styles.css`, `main.js` — all styling and behaviour (no frameworks, no build step needed to serve).
- `images/` — optimised WebP photos (real Milife photography).
- `vercel.json` — clean URLs (`/en/about`, `/ar/treatments/stroke-recovery`, `/en/book-now` …), caching and security headers.

## Editing content
Content lives in `pathways.py` (treatments), `pages.py` (inner pages), `legal.json`, `blog.json` and `i18n/` (Arabic legal + blog translations). Arabic UI strings live in `build_ar.py`.

After editing, regenerate every page:

```bash
python3 build_pages.py
```

Then commit and push; Vercel deploys automatically.

## Hosting elsewhere
The site is plain static files. On Apache hosting, `.htaccess` provides compression and caching.
