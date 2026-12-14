# UpDosByLiv

Three-page website for Livia’s bridal and occasion hairstyling and one-to-one training in Derby.

## Pages

- Home: `dist/index.html`
- Hairstyling: `dist/hairstyling.html`
- Training: `dist/training.html`

The home gallery rotates automatically in 3D. It respects reduced-motion preferences and has no arrow or pause controls. The site uses Livia’s supplied original hair and salon photographs, optimised as WebP files, alongside client and training testimonials.

## Editing and checking

The site uses static HTML, CSS and JavaScript with no package dependencies. `build.py` generates the three HTML pages and adds content hashes to stylesheet and script URLs. Edit page content in `build.py`, styles in `dist/assets/style.css`, and interactions in `dist/assets/site.js`.

After changes, run:

```sh
python3 build.py
python3 check.py
node --check dist/assets/site.js
```

Commit both the sources and regenerated `dist` files. For local preview, run `python3 -m http.server 8000 --directory dist`.

## Vercel

Import this repository into Vercel as **Other**, with output directory `dist`, no install command and no build command. The checked-in `vercel.json` applies those settings. Pushes to the connected production branch deploy automatically.

The live site is canonical at https://www.updosbylivx.co.uk/. Only that hostname is exempt from the noindex response header, so Vercel preview and default addresses stay out of search. The build also generates robots.txt and a sitemap for the three public pages.

The bundled Italianno font includes its SIL Open Font License in `dist/assets/italianno-license.txt`.
