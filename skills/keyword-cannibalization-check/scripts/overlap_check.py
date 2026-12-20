#!/usr/bin/env python3
"""Verbatim-overlap check between a draft and your existing pages. Standard library only.

Measures 10-word shingle overlap: what share of the draft's 10-word runs also
appear in each existing page. Near-duplicate passages show up even when the
wording around them changed.

Usage:
  python3 overlap_check.py draft.md --dir path/to/posts/            # .md .mdx .html .txt files
  python3 overlap_check.py draft.md --urls urls.txt                  # one URL per line
  python3 overlap_check.py draft.md --sitemap https://example.com/sitemap.xml --limit 200
  python3 overlap_check.py --dir path/to/posts/ --all-pairs          # audit a whole folder

Options:
  --n 10            shingle size in words
  --ceiling 5       flag pairs at or above this percent
  --exclude "text"  ignore a boilerplate passage that is supposed to repeat (repeatable)

Output: the top matches with overlap %, then the shared passages for any pair over the ceiling.
Lines starting with "!!" are over the ceiling. It edits nothing.
"""
import argparse
import glob
import html
import os
import re
import sys
import urllib.request


def clean(raw):
    raw = re.sub(r"^---.*?---", " ", raw, count=1, flags=re.S)  # front matter
    raw = re.sub(r"<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", raw)          # markdown images
    raw = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", raw)        # markdown links -> text
    raw = html.unescape(raw).lower()
    return re.findall(r"[a-z0-9$%']+", raw)


def shingles(words, n):
    return {" ".join(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (overlap_check.py)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def load_corpus(a):
    docs = {}
    if a.dir:
        for ext in ("md", "mdx", "html", "htm", "txt"):
            for p in glob.glob(os.path.join(a.dir, "**", f"*.{ext}"), recursive=True):
                docs[p] = open(p, encoding="utf-8", errors="replace").read()
    urls = []
    if a.urls:
        urls += [u.strip() for u in open(a.urls) if u.strip() and not u.startswith("#")]
    if a.sitemap:
        x = fetch(a.sitemap)
        locs = re.findall(r"<loc>(.*?)</loc>", x)  # sitemaps are often one line: never grep -c
        if any(l.endswith(".xml") for l in locs):  # sitemap index
            for sm in [l for l in locs if l.endswith(".xml")]:
                urls += re.findall(r"<loc>(.*?)</loc>", fetch(sm))
        else:
            urls += locs
    for u in urls[: a.limit]:
        try:
            docs[u] = fetch(u)
        except Exception as e:  # keep going; report what could not be read
            print(f"skip {u}: {e}", file=sys.stderr)
    return docs


def shared_runs(a_words, other_sh, n):
    """Merge consecutive shared shingles into readable passages."""
    runs = []
    for i in range(len(a_words) - n + 1):
        if " ".join(a_words[i:i + n]) in other_sh:
            if runs and i <= runs[-1][1]:
                runs[-1][1] = i + n          # extend the current passage
            else:
                runs.append([i, i + n])      # start a new passage
    return [" ".join(a_words[s:e]) for s, e in runs]


def main():
    ap = argparse.ArgumentParser(description="10-word shingle overlap between a draft and existing pages.")
    ap.add_argument("draft", nargs="?", help="Draft file (.md/.html/.txt). Omit with --all-pairs.")
    ap.add_argument("--dir"); ap.add_argument("--urls"); ap.add_argument("--sitemap")
    ap.add_argument("--limit", type=int, default=300, help="Max URLs to fetch")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--ceiling", type=float, default=5.0)
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--exclude", action="append", default=[], help="Boilerplate passage to ignore")
    ap.add_argument("--all-pairs", action="store_true", help="Compare every page in the corpus with every other")
    a = ap.parse_args()
    if not (a.dir or a.urls or a.sitemap):
        ap.error("give --dir, --urls or --sitemap")
    if not a.draft and not a.all_pairs:
        ap.error("give a draft file, or --all-pairs")

    excl = set()
    for e in a.exclude:
        excl |= shingles(clean(e), a.n)

    corpus = {k: clean(v) for k, v in load_corpus(a).items()}
    corpus_sh = {k: shingles(w, a.n) - excl for k, w in corpus.items()}
    print(f"corpus: {len(corpus)} pages, shingle size {a.n}, ceiling {a.ceiling}%")

    pairs = []
    if a.all_pairs:
        keys = sorted(corpus_sh)
        for i, x in enumerate(keys):
            for y in keys[i + 1:]:
                sx, sy = corpus_sh[x], corpus_sh[y]
                if sx and sy:
                    pct = 100 * len(sx & sy) / min(len(sx), len(sy))
                    pairs.append((pct, x, y))
    else:
        dw = clean(open(a.draft, encoding="utf-8", errors="replace").read())
        dsh = shingles(dw, a.n) - excl
        if not dsh:
            sys.exit("!! draft too short to measure")
        for k, s in corpus_sh.items():
            if os.path.abspath(k) == os.path.abspath(a.draft):
                continue
            pct = 100 * len(dsh & s) / len(dsh)
            pairs.append((pct, a.draft, k))

    pairs.sort(reverse=True)
    for pct, x, y in pairs[: a.top]:
        flag = "!!" if pct >= a.ceiling else "  "
        print(f"{flag} {pct:5.1f}%  {x}  <->  {y}")

    over = [p for p in pairs if p[0] >= a.ceiling]
    for pct, x, y in over[:5]:
        print(f"\n-- shared passages ({pct:.1f}%): {y}")
        xw = corpus.get(x) or clean(open(x, encoding="utf-8", errors="replace").read())
        for run in shared_runs(xw, corpus_sh[y], a.n)[:8]:
            print(f"   \"{run[:220]}{'...' if len(run) > 220 else ''}\"")
    if not over:
        print(f"\nno pair at or above {a.ceiling}%")


if __name__ == "__main__":
    main()
