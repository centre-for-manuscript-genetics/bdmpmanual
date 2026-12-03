# BDMP Encoding Manual — static site

A static, read-only copy of the BDMP Encoding Manual (formerly a WordPress site
at bdmpmanual.uantwerpen.be), built for GitHub Pages. It contains only the
information pages: no accounts, log-in, comments or forum.

## Layout

- `*.md`, `general-remarks/`, `the-tags/`, `more-info/`, `_posts/` — the original
  WordPress export (source content, WordPress shortcodes and all).
- `build.py` — converts that export into plain HTML (Python 3, standard library only).
- `site-assets/` — the stylesheet, script and icon copied into the site.
- `docs/` — **the generated website**. This is the folder GitHub Pages serves.

## Rebuild after editing content

```bash
python3 build.py
```

This regenerates `docs/` from scratch. Only images and downloads that pages
actually link to are copied from `wp-content/uploads/`.

To preview locally:

```bash
python3 -m http.server 8000 --directory docs
```

then open http://localhost:8000.

## Publish on GitHub Pages

1. Push this folder to a GitHub repository (the large `wp-content/` folder is not
   needed for the site itself; you can leave it out of the repository if you like,
   since `docs/` already holds copies of the files the pages use).
2. In the repository, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, pick your
   branch (e.g. `main`) and the **`/docs`** folder, and save.

All links in the site are relative, so it works both at
`https://<user>.github.io/<repository>/` and on a custom domain.

## What was left out or changed

- Pages about logging in, the WordPress dashboard, the forum and its known
  issues, and the empty Tutorials page.
- The "Subscribe" paragraph on the Contact page (it required an account).
- Links to the forum or log-in pages are turned into plain text.
- The old "How to Read the Manual" page now lives under More Info.
- The Diagram page is listed under "3. What to do with…".
- The News and Updates page shows all former blog posts.
- A search box (client-side, no server needed) replaces the WordPress search.
