---
name: serp-reality-check
description: Kills bad keyword targets before anyone writes a word. Takes a keyword (or a short list) that already passed a volume check, reads the live Google results and AI Overview, and runs seven reality checks that numbers alone miss - the AI Overview is about a different entity, the vendor's own docs own the query, AI answers absorb the click, the searcher wants something you don't sell, the volume is a hype spike, the "demand" is phantom, or one of your pages already ranks. Returns GO, REFRAME or KILL per keyword with the reason. Use when someone says "should we target this keyword", "validate these keywords", "is this keyword worth it", "check the SERP" or before writing any new page. Do NOT use to generate keyword ideas (use keyword-research) or to plan a whole calendar (use seo-content-strategy).
version: 1.0.0
---

# SERP Reality Check

A keyword can pass every numeric filter (volume, difficulty, CPC, trend) and still be wrong to target. This skill is the step between "the numbers look good" and "start writing". It looks at what Google and AI search actually show for the query and asks whether a page from this site can win there and whether winning would pay.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Your site | |
> | What you sell (products, services, offers) | |
> | Who you want arriving | |
> | Data source | DataForSEO / Search Console / another SEO tool / manual Google search |

## What it needs
- **The live SERP** for each keyword: organic results, AI Overview text and its sources, People Also Ask, and any video or forum blocks. Any SERP API works. Without one, search Google in a private window (set to your target country) and paste or screenshot what you see.
- **Volume history** (12+ months) if your tool has it. Google Trends works as a free stand-in for the shape of the curve.
- **Your own pages**: a sitemap URL or a folder of posts, for the cannibalization check.
- Optional: Search Console query data, for check 6.

## The seven checks

Run all seven on every keyword. One failed check is enough for KILL or REFRAME.

### 1. Entity check: what is the AI Overview actually about?
Read the AI Overview's subject, not just its source domains. Commercial-looking words can resolve to a news story, a company, a person or a product that shares the words. Example shape: "ai agents for social media" looks like a tools query, but the AI Overview and top results are all about one viral app with that name. A domain-level glance shows Wikipedia and news sites and looks like a normal informational SERP. **Fail:** the overview and top results describe a different entity than your page would.

### 2. Platform lock: does the vendor own the query?
When the keyword contains a product or platform name, check whether that company's own docs, help center or product pages hold the top spots and the AI Overview sources. A third-party page rarely moves a vendor's own documentation off a query about the vendor's product, and a title rewrite will not change that. **Fail:** the vendor's own domains hold 2+ of the top 3 and the AI Overview cites them. **Reframe:** look for the long-tail version the vendor does not answer, where forums, newsletters and small blogs already rank ("how to create X for Y" instead of "X").

### 3. Absorption: will an AI answer take the click?
Definitional and simple factual queries ("what is X", "X meaning", "how many Y") are what AI Overviews answer in full. Ranking for them sends little traffic and the visitors who do click are early, low-intent browsers. **Fail:** the query is definitional and an AI Overview answers it completely. **Prefer:** queries where the searcher is already doing the work: comparing, choosing, fixing, building ("X strategy for Y", "X vs Y", "best X for Y").

### 4. Offer match: does the searcher want what you sell?
Read the top 5 results and ask what the searcher is trying to do. "X services" or "X agency" SERPs full of agency service pages mean the searcher wants to hire someone. If you sell a tool or a course, that traffic will not convert even if you rank. **Fail:** the dominant result type serves an intent you do not sell to.

### 5. Shape of the curve: real demand or a spike?
Look at 12-24 months of volume. Steady or rising is demand. A curve that jumps from near zero to thousands in a month or two and then drops is a news spike or hype cycle. The averaged monthly number hides it. **Fail:** most of the year's volume sits in one or two months, or the term has fallen by a third or more over the last two quarters. **Reframe:** find the stable adjacent term.

### 6. Phantom demand: are the impressions real?
When the keyword idea came from Search Console, check that the queries driving a page's impressions have measurable search volume. A page often gets most of its impressions from long, specific queries at position 30+ that have no real volume, while the terms with real demand sit unranked. Re-targeting a page at its top impression queries optimizes for nothing. **Fail:** the target has no measurable volume and its impressions come from positions beyond page 3.

### 7. Already owned: does one of your pages rank for it?
Search the keyword and check whether any page on your site already ranks, even if the page is about something broader. A section or comparison table inside an existing post can rank for a query the post never targeted. Also check the parent term: a narrow "X vs Y" with zero volume can sit under a fast-growing "X". **Fail:** an existing page ranks in the top 20. Improve that page instead of writing a competing one (run **keyword-cannibalization-check**).

## Output

```
# SERP Reality Check: [keyword list]

| Keyword | Volume | Verdict | Failed check | Why (one line) | Do instead |
|---|---|---|---|---|---|
| ai seo services | 1,000 | KILL | 4 offer | SERP is agency service pages; we sell a course | target "ai seo strategy" |
| [tool] skills | 30,000 | REFRAME | 2 platform | vendor docs #1-#3 and cited in AIO | "how to create [tool] skills" |
| ... | | GO | none | | write it |

## Notes per keyword
[AI Overview subject in one line, top 5 result types, curve shape, any of our pages ranking]
```

## Rules
- Read the SERP yourself for every keyword. Never infer it from volume, difficulty or the keyword text.
- GO requires all seven checks to pass. Say which checks could not run (no history, no Search Console) instead of passing them silently.
- A KILL is a good result. It saves the cost of a page that would never pay.
