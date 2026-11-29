"""Build SaveStack marketing pages.

Writes every page defined in tools/pages.py to its existing URL path
(e.g. /about -> about.html) and syncs the shared header/footer into the
hand-written homepage (index.html). Does not touch insiders.html.

Usage: python3 tools/build_pages.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from layout import page, header, footer
from pages import PAGES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Contact form endpoint (Formspree URL). Empty = mailto fallback.
FORM_ENDPOINT = ""

def out_path(path):
    return os.path.join(ROOT, path.strip("/") + ".html")

def set_endpoint(html):
    return re.sub(r'(id="contact-form" data-endpoint=")[^"]*(")', r"\g<1>" + FORM_ENDPOINT + r"\2", html)

def main():
    for path, p in PAGES.items():
        html = page(path, p["title"], p["description"], p["body"])
        html = set_endpoint(html)
        if "—" in html:
            print("WARNING: em dash in", path)
        with open(out_path(path), "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", out_path(path).replace(ROOT + "/", ""))

    # Sync header/footer into the homepage
    idx = os.path.join(ROOT, "index.html")
    s = open(idx, encoding="utf-8").read()
    s = re.sub(r"<!-- SITE HEADER START.*?<!-- SITE HEADER END -->", lambda m: header("/", cta_href="#contact"), s, flags=re.S)
    s = re.sub(r"<!-- SITE FOOTER START.*?<!-- SITE FOOTER END -->", lambda m: footer(), s, flags=re.S)
    s = set_endpoint(s)
    open(idx, "w", encoding="utf-8").write(s)
    print("synced index.html")

if __name__ == "__main__":
    main()
