---
name: post-publish-seo-check
description: Fresh-eyes SEO and AI-search pass on a page that just went live. Runs a bundled script against the live URL (title, meta, canonical, robots, H1, JSON-LD, keyword placement, definitional sentence, question H2s, FAQ answer lengths, paragraph bloat, repeated figures, links, alt text), then the judgment checks a script cannot do - citable sentences, demand gaps, restated conclusions - and returns a short fix list. Use when someone says "check this post", "SEO check this page", "is this optimized for AI search", "post-publish check", "on-page SEO review" or right after publishing anything. Do NOT use for whole-site audits or on pages that already rank and are cited (run ai-citation-guard first).
version: 1.0.0
---

# Post-Publish SEO Check

Pages pass their writing checks and still go live with a 75-character title, a missing canonical, a buried answer or the same conclusion stated three times. This pass catches that on the live page, while fixes are cheap and nothing ranks yet.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Your site | |
> | Typical length for this kind of page on your site | e.g. 1,200-1,800 words |
> | Keyword data source (optional) | DataForSEO / Search Console / other / none |

## Step 1: Run the script

`scripts/page_check.py` (Python 3.9+, standard library only):

```bash
python3 scripts/page_check.py https://example.com/blog/my-post/ --keyword "target keyword"
python3 scripts/page_check.py --file saved.html --keyword "target keyword"   # for staging or blocked pages
```

It prints facts and flags. Act on every line starting with `!!`, or write down why it is fine (for example, a long title that is deliberate). The script reads the main content from `<article>` or `<main>` when the page has one, so very unusual templates may need `--file` with a trimmed copy.

## Step 2: Judgment checks

**Citable sentences.** AI answers lift self-contained sentences. Check that each key claim (a price, a date, a test result, a definition, a "best for" verdict) works when read alone: subject named, number included, source or date in the same sentence. "It costs $29" fails out of context. "Acme's Starter plan costs $29 a month (pricing page, checked [Month Year])" travels.

**Answer first.** The page should say what the thing is, or answer the query, in the first 2-3 paragraphs, before the story or the setup. A finding that corrects a common mistake gets its own short paragraph.

**Question-shaped headings where the query is a question.** "How much does X cost?" matches the query better than "X pricing breakdown".

**FAQ.** If the page has one: 3-5 questions, answers roughly 40-90 words, every figure identical to the body. Questions should come from real searcher or customer language (People Also Ask, sales calls, support tickets), not invented filler.

**Demand gaps (optional, needs keyword data).** Pull volume for the main keyword plus 4-8 close variants in one request. If a high-intent variant is uncovered, cover it by swapping a weaker FAQ or retitling an H2, not by adding length.

**Bloat.** The most common source is one conclusion restated in the body, the verdict and the FAQ. Keep it where it is argued, plus one FAQ answer if the question is real. Also cut transitions that announce the next section and hedges repeated after their first use. Total length over your typical range needs a reason.

**Links.** 3-6 internal links out to pages a reader would actually want next. Then find 2-4 existing pages on your site that already discuss this topic and add a link from each to the new page, using an existing phrase in a relevant paragraph where possible. Vary the anchor text.

## Step 3: Report

```
# Post-Publish Check: [URL]

Script flags fixed: [list]
Script flags accepted as-is: [flag, reason]

Fixes:
1. [highest impact first, with the exact new text]
2. ...

Inbound links to add:
| From page | Paragraph | Anchor |

Left alone: [anything checked and fine]
```

## Rules
- Fix, don't rewrite. The page already passed its writing process. This is a polish and wiring pass.
- If the page is already ranking or cited in AI answers, stop and run **ai-citation-guard** first.
- Re-run the script after fixes and confirm the `!!` lines are gone.
