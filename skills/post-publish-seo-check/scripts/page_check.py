#!/usr/bin/env python3
"""Measurable SEO and AI-search checks for one live page. Standard library only.

Usage:
  python3 page_check.py https://example.com/blog/my-post/ --keyword "my keyword"
  python3 page_check.py --file saved-page.html --keyword "my keyword"

It prints facts and flags. It makes no judgment calls and edits nothing.
Lines starting with "!!" need a look. Exit code is 0 unless the page cannot be read.

Checks:
  basics    HTTP status, <title> length, meta description length, canonical,
            robots meta, H1 count, JSON-LD @type list, og:image
  keyword   keyword in title, H1, first paragraph, meta description, URL, any H2
  citable   a definitional "X is a/an/the ..." sentence in the first 3 paragraphs,
            dated claims (month + year), question-shaped H2s
  faq       FAQ heading present vs FAQPage JSON-LD present, FAQ answer word counts
  bloat     total words, words per H2 section, paragraph lengths, figures repeated 3+ times
  links     internal and external links out, images missing alt text
"""
import argparse
import html
import json
import re
import statistics
import sys
import urllib.parse
import urllib.request

MONTHS = r"(January|February|March|April|May|June|July|August|September|October|November|December)"


def plain(s):
    s = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", s, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (page_check.py)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser(description="SEO + AI-search checks for one page.")
    ap.add_argument("url", nargs="?", help="Live URL to check")
    ap.add_argument("--file", help="Read a saved HTML file instead of fetching")
    ap.add_argument("--keyword", default="", help="Target keyword (optional)")
    ap.add_argument("--para-cap", type=int, default=70, help="Flag paragraphs over this many words")
    ap.add_argument("--section-cap", type=int, default=450, help="Flag H2 sections over this many words")
    a = ap.parse_args()
    if not a.url and not a.file:
        ap.error("give a URL or --file")

    if a.file:
        code, page = 200, open(a.file, encoding="utf-8", errors="replace").read()
        url = a.url or ""
    else:
        url = a.url
        code, page = fetch(url)
    kw = a.keyword.lower().strip()
    host = urllib.parse.urlparse(url).netloc.lower() if url else ""

    print(f"== BASICS {url or a.file} -> HTTP {code}")
    if code != 200:
        print("!! page did not return 200")
    m = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
    title = plain(m.group(1)) if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', page, re.I)
    desc = html.unescape(m.group(1)) if m else ""
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\']([^"\']+)', page, re.I)
    canon = m.group(1) if m else ""
    m = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*content=["\']([^"\']*)', page, re.I)
    robots = m.group(1) if m else ""
    h1s = [plain(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", page, re.S | re.I)]
    h2s = [plain(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", page, re.S | re.I)]
    types = []
    for blob in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', page, re.S | re.I):
        types += re.findall(r'"@type"\s*:\s*"([^"]+)"', blob)
    og = re.search(r'property=["\']og:image["\']', page, re.I)

    print(f"title ({len(title)} chars): {title}" + ("   !! over 60 chars, may truncate" if len(title) > 60 else "") + ("   !! missing" if not title else ""))
    print(f"meta description ({len(desc)} chars): {desc}" + ("   !! outside 120-160 chars" if not 120 <= len(desc) <= 160 else ""))
    print(f"canonical: {canon or '!! missing'}")
    if canon and url and canon.rstrip('/') != url.split('#')[0].split('?')[0].rstrip('/'):
        print("!! canonical points to a different URL; confirm that is intended")
    if robots:
        print(f"robots meta: {robots}" + ("   !! page asks not to be indexed or snippeted" if re.search(r"noindex|nosnippet|none", robots, re.I) else ""))
    print(f"H1 count: {len(h1s)} {h1s}" + ("" if len(h1s) == 1 else "   !! expected exactly 1"))
    print(f"JSON-LD types: {sorted(set(types)) or '!! none'}")
    print(f"og:image: {'yes' if og else '!! missing'}")

    # Main content: prefer <article> or <main>, else body.
    m = re.search(r"<article[^>]*>(.*?)</article>", page, re.S | re.I) or re.search(r"<main[^>]*>(.*?)</main>", page, re.S | re.I) or re.search(r"<body[^>]*>(.*?)</body>", page, re.S | re.I)
    main_html = m.group(1) if m else page
    paras = [plain(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", main_html, re.S | re.I)]
    paras = [p for p in paras if len(p.split()) >= 5]
    text = plain(main_html)

    if kw:
        print(f"\n== KEYWORD '{kw}'")
        checks = {
            "title": kw in title.lower(),
            "H1": any(kw in h.lower() for h in h1s),
            "first paragraph": bool(paras) and kw in paras[0].lower(),
            "meta description": kw in desc.lower(),
            "URL": kw.replace(" ", "-") in url.lower(),
            "an H2": any(kw in h.lower() for h in h2s),
        }
        for k, v in checks.items():
            print(f"{'ok' if v else '!!'} {k}")

    print("\n== CITABLE")
    defin = [p for p in paras[:3] if re.search(r"\b(is|are) (a|an|the)\b", p, re.I)]
    print("definitional sentence in first 3 paragraphs: " + ("yes" if defin else "!! none found (answer-first pages state what the thing is early)"))
    dated = re.findall(MONTHS + r"\s+(\d{1,2},\s+)?20\d\d", text)
    print(f"dated claims (month + year): {len(dated)}")
    qh2 = [h for h in h2s if h.endswith("?") or re.match(r"(how|what|why|when|which|who|can|does|is|are|should)\b", h, re.I)]
    print(f"question-shaped H2s: {len(qh2)} of {len(h2s)}")

    print("\n== FAQ")
    faq_h = [h for h in h2s if re.search(r"\bFAQ|frequently asked|common questions", h, re.I)]
    has_schema = "FAQPage" in types
    print(f"FAQ heading: {'yes' if faq_h else 'no'}   FAQPage JSON-LD: {'yes' if has_schema else 'no'}")
    if faq_h and not has_schema:
        print("!! FAQ section without FAQPage markup (optional; Google shows FAQ rich results only for some sites, but the markup still describes the page)")
    if faq_h:
        seg = re.split(r"<h2[^>]*>", main_html, flags=re.I)
        for s in seg:
            if re.search(r"FAQ|frequently asked|common questions", plain(s[:300]), re.I):
                ans = [plain(x) for x in re.findall(r"<p[^>]*>(.*?)</p>", s, re.S | re.I)]
                lens = [len(x.split()) for x in ans if len(x.split()) >= 10]  # skip bylines, labels, author boxes
                if lens:
                    out = [n for n in lens if n < 25 or n > 90]
                    print(f"FAQ answer paragraph lengths: {lens}" + (f"   !! {len(out)} outside 25-90 words" if out else ""))
                break

    print("\n== BLOAT")
    total = len(text.split())
    print(f"main-content words: {total}")
    sections = re.split(r"<h2[^>]*>", main_html, flags=re.I)[1:]
    for s in sections:
        head = plain(s.split("</h2>")[0])[:60]
        n = len(plain(s).split())
        if n > a.section_cap:
            print(f"!! section '{head}' has {n} words (cap {a.section_cap})")
    lens = [len(p.split()) for p in paras]
    if lens:
        print(f"paragraphs: {len(lens)}, median {statistics.median(lens):.0f} words, longest {max(lens)}")
        long = [n for n in lens if n > a.para_cap]
        if long:
            print(f"!! {len(long)} paragraphs over {a.para_cap} words")
        if statistics.median(lens) > 45:
            print("!! median paragraph over 45 words; split where the thought changes")
    figs = re.findall(r"(?:\$\s?\d[\d,]*(?:\.\d+)?|\b\d[\d,]*(?:\.\d+)?\s?%|\b\d{1,3}(?:,\d{3})+\b)", text)
    rep = {f: c for f, c in ((f, figs.count(f)) for f in set(figs)) if c >= 3}
    if rep:
        print(f"!! figures repeated 3+ times (the same point restated?): {rep}")

    print("\n== LINKS")
    hrefs = re.findall(r'<a[^>]+href=["\']([^"\'#]+)', main_html, re.I)
    internal, external = [], []
    for h in hrefs:
        full = urllib.parse.urljoin(url, h) if url else h
        (internal if not host or urllib.parse.urlparse(full).netloc.lower() in ("", host) else external).append(full)
    print(f"internal links: {len(internal)}   external links: {len(external)}")
    if not internal:
        print("!! no internal links out of the main content")
    imgs = re.findall(r"<img[^>]*>", main_html, re.I)
    noalt = [i for i in imgs if not re.search(r'alt=["\'][^"\']+', i, re.I)]
    print(f"images: {len(imgs)}" + (f"   !! {len(noalt)} missing alt text" if noalt else ""))


if __name__ == "__main__":
    try:
        main()
    except (urllib.error.URLError, OSError) as e:
        sys.exit(f"!! could not read the page: {e}")
