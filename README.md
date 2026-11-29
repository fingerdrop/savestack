# savestack.com

Static site served by Cloudflare Pages straight from this repo (no build step).

## Structure
- `index.html`: homepage (hand-written)
- `assets/css/site.css`, `assets/js/site.js`: shared styles and scripts (no dependencies)
- `assets/img/`, `assets/fonts/`: images and self-hosted fonts (Manrope, Inter; OFL)
- `tools/`: page generator for every other marketing page
- `insiders.html`, `js/`, `images/`: legacy Framer export, kept as-is for the Insiders page

## Editing pages
Copy for all non-homepage marketing pages lives in `tools/pages.py`. Shared header,
footer and `<head>` live in `tools/layout.py`. After editing, run:

    python3 tools/build_pages.py

This rewrites the page files at their existing URLs and syncs the header and footer
into `index.html`. Commit the generated `.html` files.

## Contact form
Set `FORM_ENDPOINT` in `tools/build_pages.py` to the Formspree form URL
(`https://formspree.io/f/xxxxxxx`) and run the build. While it's empty, the form
falls back to opening a pre-filled email to info@savestack.com.

## Switching to Avenir
Add `@font-face` rules for licensed Avenir web font files at the top of `site.css`
and change `--font-head` and `--font-body`.
