---
name: ai-citation-source-finder
description: Finds the third-party pages AI search already trusts for your category (listicles, comparisons, review sites, directories, forum threads) and turns them into a tiered placement target list with a specific pitch angle for each. Works from an ai-visibility-tracker baseline or from scratch. Use when someone says "get mentioned in AI answers", "which sites does ChatGPT cite", "off-site GEO", "digital PR for AI search", "get on listicles", "brand mentions for AI visibility" or "why does AI recommend our competitor". Do NOT use for on-page fixes or for link-building that ignores AI citations.
version: 1.0.0
---

# AI Citation Source Finder

AI answers lean heavily on pages you do not own: roundups, "best X" lists, comparisons, review sites and community threads. If those pages name a competitor and not you, the AI answer usually does too. This skill finds the specific pages that feed the answers in your category and what it would take to get on each one.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Brand and domain | |
> | Competitors (3-5) | |
> | What makes you the right pick, and for whom (one line each) | |
> | Proof you can offer a writer (data, free account, quote, case study) | |
> | Who will do outreach, and hours per week | |

## Step 1: Collect cited URLs
**Best source:** the "third-party pages AI cites" list from an **ai-visibility-tracker** baseline.

**From scratch:** run 5-10 buyer prompts ("best X for Y", "X alternatives", "X vs Y") on ChatGPT, Perplexity, Gemini, Claude and Google with web search on, and copy every cited URL. Also add the top 10 organic results for each "best X" query, since AI answers often draw from them. Resolve redirect links to the real domain.

## Step 2: Classify each page

| Type | Examples | How you get on it |
|---|---|---|
| **Editorial roundup** | "10 best X tools" on a blog or publication | Pitch the author an update with a real reason to include you |
| **Comparison** | "X vs Y" on a third-party site | Offer missing facts, a fair correction or a test account |
| **Review site / directory** | G2, Capterra, Clutch, Yelp, industry directories | Claim the profile, complete it, ask real customers for reviews |
| **Community thread** | Reddit, Quora, niche forums | Join honestly from a disclosed account and answer within the community's rules. Never astroturf. |
| **Competitor-owned page** | A competitor's "best X" list | Skip. They will not list you fairly. |
| **Pay-to-play list** | Pages that sell placements | Note it. Paying may work, but disclose it where rules require, and expect AI systems and readers to weigh it less. |

## Step 3: Score and tier

For each page: times cited across prompts and surfaces, whether a competitor is named on it, whether you are already on it, and how reachable the owner is (named author with contact, editorial team, or no contact).

- **Tier 1:** cited 2+ times, competitors named, you absent, reachable author.
- **Tier 2:** cited once, or you are on it but described weakly or wrongly.
- **Tier 3:** low citation count or hard to reach.

**"Cited but not recommended" is its own fix.** When an AI answer cites your page but recommends a competitor, compare the competitor's cited passage with yours. Usually they state a specific, countable claim (a price, a limit, a result) that you bury or lack. Fix that on the page the answer retrieves. It is often faster than any outreach.

## Step 4: Write the pitch angle (one line per page)
A pitch works when it makes the writer's page better. Good reasons:
- The page is out of date (a tool on it shut down or changed pricing) and you are a fit for the gap.
- You have data the page lacks (an original stat, a test result).
- A specific reader segment the page names is your exact customer.
Bad reason: "we'd love to be included."

## Output

```
# AI Citation Sources: [category] ([date])

| Tier | URL | Type | Cited (times / surfaces) | Competitors on it | You on it? | Contact | Pitch angle |

## Cited-but-not-recommended fixes
| Prompt | Competitor recommended | Their cited claim | Our page | Claim to add |

## Plan
Pitches per week: [N] | Goal: [placements in 60 days] | If ~20 pitches get no replies, change the pitch, not the volume.
```

## Rules
- Never invent a contact, a statistic or a customer quote for a pitch.
- Keep outreach contact details out of shared documents unless the owner approves.
- Re-run the visibility baseline after 60-90 days to see whether new placements changed the answers.
