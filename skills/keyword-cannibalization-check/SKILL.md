---
name: keyword-cannibalization-check
description: Decides whether a new page should exist at all, or whether the topic belongs inside a page you already have. Measures verbatim overlap between a draft (or planned topic) and your existing pages with a bundled script, checks the live SERP for any of your pages already ranking for the target, checks the parent term, and returns NEW PAGE, FOLD IN or MERGE. Also audits a whole folder of posts for pairs that compete. Use when someone says "keyword cannibalization", "do we already have a post on this", "duplicate content check", "should this be a new post", "two of our pages compete" or before publishing any new post on a crowded topic. Do NOT use for scaled-content pattern checks across a site (use scaled-content-audit) or for keyword discovery.
version: 1.0.0
---

# Keyword Cannibalization Check

Two pages on one site chasing the same query split the signals and often both lose. The usual tools catch only half of it: a text-similarity check misses a post that ranks for the query from one section, and a keyword grep misses a page that owns the query with a different vocabulary. This skill runs both checks plus the SERP.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Where your posts live | folder path (`.md`, `.mdx`, `.html`) or sitemap URL |
> | Boilerplate that repeats on purpose | e.g. affiliate disclosure, author box text |
> | SERP data source | SERP API / Search Console / manual Google search |

## The script

`scripts/overlap_check.py` (Python 3.9+, standard library only) measures 10-word shingle overlap: the share of the draft's 10-word runs that also appear in each existing page. It prints the top matches and the shared passages.

```bash
# Draft vs a folder of posts
python3 scripts/overlap_check.py draft.md --dir content/blog/ --exclude "As an affiliate, I may earn"

# Draft vs a live site
python3 scripts/overlap_check.py draft.md --sitemap https://example.com/sitemap.xml --limit 300

# Audit every pair in a folder
python3 scripts/overlap_check.py --dir content/blog/ --all-pairs
```

**Ceiling: 5%.** This is a working rule of thumb, not a Google number: with boilerplate excluded, distinct posts on the same site usually sit well under it. At or above 5%, read the shared passages: they locate the copied or templated sections. When page templates inject shared blocks (CTAs, author boxes), measure the rendered pages (`--sitemap` or `--urls`), not just the source files.

## Workflow

### Step 1: Text overlap
Run the script against the draft (or, before a draft exists, against the closest existing posts by topic). Note any pair at or above the ceiling.

### Step 2: The SERP check (catches what text overlap misses)
Search the target keyword and 2-3 variants. Does any page on your site rank in the top 20? A post can rank for a query from a single H2, a comparison table or an FAQ, with almost no shared text and only one or two mentions of the term. **If an existing page ranks, that page owns the topic** whatever the overlap number says.

With Search Console: filter queries containing the target term and look at which of your URLs get impressions. Two URLs trading positions for the same query over time is cannibalization in action.

### Step 3: The parent-term check
If the target has little or no volume ("X vs Y", "X for Z"), check the parent term ("X"). A narrow query with no volume can sit under a parent that is growing fast, which changes the decision: the parent may deserve its own page, and the narrow query belongs inside it.

### Step 4: Decide

| Finding | Verdict |
|---|---|
| Overlap under 5%, no existing page ranks, distinct intent | **NEW PAGE** |
| An existing page ranks top 20, or overlap 5%+ | **FOLD IN**: add the topic to that page as an H2 or FAQ |
| Two existing pages split the same query | **MERGE**: keep the stronger URL (more clicks, links, citations), move the unique content over, redirect the weaker one |

Before folding into or merging a page that ranks or is cited in AI answers, run **ai-citation-guard** on it so the addition stays additive.

## Output

```
# Cannibalization Check: [target keyword]

Overlap (top 5):
| Existing page | Overlap % | Shared passages |

SERP: [our URL] ranks #[n] for "[query]" / none of our pages in top 20
Parent term: "[parent]" [volume, trend]

Verdict: NEW PAGE / FOLD IN to [URL] / MERGE [A] into [B]
Why: [one or two lines]
```

## Notes
- Re-measure after a de-duplication pass. Rewrites often "finish" without moving the number.
- A saturated cluster (many roundups on overlapping tools) is a sign to fold new keywords into existing posts instead of adding more of them.
