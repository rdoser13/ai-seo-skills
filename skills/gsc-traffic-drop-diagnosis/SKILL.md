---
name: gsc-traffic-drop-diagnosis
description: Diagnoses a traffic or impressions drop in Google Search Console before anyone "fixes" anything. Separates real ranking losses from reporting noise (AI and bot query noise leaving, seasonality, a front-loaded drop that already recovered), checks pages flagged as not indexed for AI Overview citations and missing internal links, and ends with a short list of pages that truly need work. Use when someone says "our traffic dropped", "impressions fell off a cliff", "Search Console shows a drop", "why did we lose rankings", "crawled currently not indexed" or "was it a Google update". Do NOT use for a full technical audit or for planning new content.
version: 1.0.0
---

# GSC Traffic Drop Diagnosis

A Search Console chart pointing down creates urgency. Often the urgency is wrong: the drop is noise, already over, or in a metric that does not pay. This skill finds out which drop you have, then names the few pages that need real work.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Search Console property | |
> | Access | Search Console MCP or API / CSV exports / screenshots |
> | Known changes (redesign, migration, big edits) and dates | |

## Step 1: Pull two windows, always
Pull the last **28 days vs the previous 28**, and the last **7 days vs the previous 7**. Site level first: clicks, impressions, CTR, average position.

A drop that looks serious over 28 days can be flat or up over the last 7, because the loss happened early in the window and already stopped. A 28-day-only read manufactures urgency. If the 7-day window is flat or up, say so first.

## Step 2: Classify the drop

| Pattern | Most likely cause | Action |
|---|---|---|
| Impressions fall hard (3x or more the click drop), clicks fall a little, **CTR rises** | Low-value impressions left: bot, AI-agent or tool queries that never clicked, or a SERP feature change | Not a ranking loss. Judge on clicks and position. Do not report the CTR rise as a win (the denominator shrank). |
| Clicks and position fall together on specific pages | Real ranking loss | Go to Step 3 for those pages |
| Clicks fall, position steady, impressions steady | CTR loss: new AI Overview, ads or SERP features above you, or a worse title | Check the live SERP for the top queries |
| Whole site drops on one date | Site-wide event: core update, migration, robots or noindex change, server errors | Check the date against known changes, Google's status dashboard and the indexing report |
| Same dip a year ago | Seasonality | Compare year over year before acting |

Judge the site on **clicks and average position**, never impressions alone.

## Step 3: Page level (only for real losses)
List pages with the biggest click loss (not impression loss). For each:
1. Which queries lost clicks, and did position or CTR move?
2. Search the top query now. What changed on the page: a new AI Overview, a new competitor, a forum or video block?
3. Did the page change recently (edits, title change, date reset)? A recent edit followed by a loss is the first suspect.
4. Before proposing edits to any page that still ranks, run **ai-citation-guard** on it.

## Step 4: "Crawled, currently not indexed" and "Discovered, not indexed"
Before treating these as page defects:
1. **Check the live state first.** Search Console's indexing report can lag behind reality. Inspect the URL in Search Console and read its index status ("URL is on Google" means indexed; the separate live test only says whether the page could be indexed). Then search the page's main keyword. Google says a page must be indexed to appear in AI Overviews, so if the live AI Overview cites the page, it is indexed and working. Leave it alone.
2. **Check inbound internal links.** Count how many other pages on the site link to it in body content. A page with zero or one inbound link is effectively orphaned, and site navigation alone (a flat blog index, a footer) passes it little weight. Add 2-4 links from pages that already discuss the topic.
3. **Check site-level patterns.** If dozens of healthy pages show the same status, the cause is usually site-level authority or architecture (no topic hubs, thin linking), not the pages. Per-page rewrites will not fix it.
4. Only then look at the page itself: thin, duplicated (run **keyword-cannibalization-check**), or off-topic for the site.

## Output

```
# Traffic Drop Diagnosis: [property] ([date])

Site level:     28d vs prior 28d | 7d vs prior 7d
Clicks          -17%             | +1%
Impressions     -56%             | -8%
CTR             +0.5pp           | +0.1pp
Avg position    steady           | steady

Diagnosis: [noise / real loss on N pages / CTR loss / site-wide event / seasonal]
Plain English: [two sentences a business owner understands]

Pages that need work (real losses only):
| Page | Click loss | Cause | Next step |

Pages to leave alone:
| Page | Why (cited in AI Overview / recovering / noise) |

Not indexed: [N pages] -> [orphans to link / site-level pattern / cited, leave alone]
```

## Anti-patterns
- Reporting an impression collapse as a traffic loss.
- Acting on a 28-day window without the 7-day check.
- Rewriting "not indexed" pages before checking AI citations and internal links.
- Blaming a Google update without checking the site's own change log first.
