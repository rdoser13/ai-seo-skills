---
name: ai-citation-guard
description: Safety gate to run BEFORE editing any page that already ranks or gets cited in AI answers. Checks whether Google AI Overviews (and optionally ChatGPT, Perplexity, Gemini, Claude) cite the page, finds every cited passage, decides from the page's ranking trend whether the edit should be a re-target or additive only, and writes a do-not-touch list. Use when someone says "update this post", "refresh this page", "re-target this page at a new keyword", "rewrite the intro", "change the title", or before any content refresh, re-optimization or AI humanizer pass on a live page. Do NOT use for brand-new pages (nothing to protect yet) or for whole-site audits.
version: 1.0.0
---

# AI Citation Guard

The fastest way to lose AI search visibility is to edit a page that was already winning. A refresh, a re-target or an "improve the intro" pass can delete the exact passage Google was quoting. This gate runs first and tells the editor what is safe to change.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Your site | |
> | SERP data source | DataForSEO or another SERP API / manual Google search |
> | Search Console access? | yes / no |

## Inputs
- The page URL and the edit being proposed (new keyword, new title, rewrite, added section).
- The page's current main keyword and 2-4 close variants.
- Search Console data for the page (position and clicks over the last 3-6 months), if available.

## Step 1: Pull the AI Overview for each query
Search the page's main keyword and each variant (with a SERP API that returns AI Overview data, or manually in a private window set to the target country). For every AI Overview:
- Read **every** source list in the overview, not only the first one. Overviews often have several sections, each with its own sources.
- When your page is a source, copy the exact passage Google quotes or paraphrases and find it on your page.
- **Count every citation.** One page can be cited more than once, for different passages. Review and comparison pages often get cited for their criticism and limitations, not just their praise, so the "downsides" section can be load-bearing.

Optional: run the same queries on ChatGPT, Perplexity, Gemini and Claude with web search on, and note any answer that cites the page. Log the date and surface.

Some APIs return source links as redirect URLs. Match by destination domain, or by the page title in the source list.

## Step 2: Read the ranking trend
From Search Console or rank history, decide which state the page is in:

| State | What it looks like | Edit allowed |
|---|---|---|
| **Cited** | Page is a source in an AI Overview or AI answer | **Additive only** (see Step 3) |
| **Climbing** | Average position improving over the last 4-8 weeks, page 1 or close | Additive only; no title or date reset |
| **Stalled on real demand** | Flat on page 2-3 for a term with real volume | Targeted improvements; title test allowed |
| **Wrong target** | Ranks only for queries with no measurable volume, far from page 1 | Full re-target allowed (title, intro, main keyword) |

Decide per page, never per batch. Two pages refreshed in the same session can need opposite treatment.

## Step 3: Rules for a cited or climbing page (additive only)
- **Keep byte-identical:** the title, the H1, the main keyword, the H2 structure, the URL and every passage an AI answer quotes.
- **Allowed:** add an FAQ question worded like a live People Also Ask question, add a short section the page is missing, add a sourced fact, fix something that is wrong, add internal links.
- **Fixing a cited passage that is wrong** is the one exception. Accuracy beats the citation. Change the fact and nothing else in that passage.
- **Dates:** set an "updated" date only when the edit changed something a reader would notice. Leave the original publish date alone on a cited or climbing page unless the owner chooses otherwise (some site templates only show the publish date, so say so up front).
- **No redundancy:** before adding a table, summary box or FAQ, read the paragraphs around the insertion point. If they already state the same facts, the new block must replace them or not ship. Two chunks saying the same thing compete with each other, and no style or accuracy check will catch it.
- **Metadata and additions are separate decisions.** A title change on a page that ranks well can cost clicks even when the new title is "better". When a reviewer forces a title change, re-check the new title as a click promise before shipping.

## Step 4: Check the question is worth answering
A live People Also Ask question is not automatically worth adding. Ask whose question it is. If the person asking would never buy, join or subscribe (curiosity about a founder, trivia), it adds words without value. Prefer one FAQ with a non-obvious, decision-relevant answer over three that restate the page.

## Output (the gate report)

```
# AI Citation Guard: [URL]
Checked: [date] | Queries: [list] | Surfaces: [AIO + any others]

State: CITED / CLIMBING / STALLED / WRONG TARGET
Verdict: ADDITIVE ONLY / TARGETED EDIT / FULL RE-TARGET

## Citations found
| Query | Surface | Cited passage (exact) | Section on page |

## Do-not-touch list
- Title: "..."
- H1: "..."
- Passage: "..." (cited for [query])
- H2 order

## Safe edits
- ...

## Proposed edit vs verdict
[The requested change, and whether it passes this gate. If it fails, the closest version that passes.]
```

## Anti-patterns
- Stopping at the first citation found.
- Re-targeting a cited page at a bigger keyword where it ranks for nothing.
- Running an "AI humanizer" or full rewrite over a page that is cited.
- Bumping the publish date on a climbing page to look fresh.
- Treating a "crawled, not indexed" status in Search Console as proof a page is failing without checking the page's current index status in URL Inspection. The report can lag, and a page cited in a live AI Overview is indexed.
