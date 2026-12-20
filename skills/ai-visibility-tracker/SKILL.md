---
name: ai-visibility-tracker
description: Measures whether AI search names, cites or recommends a brand. Runs a fixed set of buyer prompts across Google AI Overviews, ChatGPT, Claude, Gemini and Perplexity, several runs each, labels every answer (absent, mentioned, own page cited, third-party page cited, recommended), and saves a baseline you can re-run in 30-90 days. Use when someone asks "does ChatGPT recommend us", "track our AI visibility", "AI search baseline", "are we cited in AI Overviews", "share of voice in AI answers" or "GEO tracking". Do NOT use to fix pages (use post-publish-seo-check or ai-citation-guard) or to pick keywords (use serp-reality-check).
version: 1.0.0
---

# AI Visibility Tracker

Find out where a brand actually stands in AI search, with evidence that holds up when someone asks "how do you know?" The output is a baseline: the same prompts, run the same way, that you re-run later to see if the work moved anything.

Most "AI visibility scores" grade how ready a page looks. This skill measures the answers themselves.

> **[ADD YOUR CONTEXT]** Fill in once. Everything below reads from it.
>
> | Field | Your answer |
> |---|---|
> | Brand name (and common misspellings) | |
> | Domain(s) you own | |
> | 3-5 real competitors | |
> | Who buys from you, in one line | |
> | Location, if you sell locally | |
> | Output folder for baselines | e.g. `ai-visibility/` |

## Rules that make the numbers trustworthy

1. **Prompts come from buyers, not from your keyword list.** Write the question a buyer types into ChatGPT before they know you exist: "Who's a good bookkeeper for a small construction company in Denver?", not "best bookkeeping services". Mix three kinds:
   - **Category asks:** "What's the best X for Y?"
   - **Problem asks:** "How do I fix Z?" (the answer may recommend a tool or provider)
   - **Comparison asks:** "X vs Y for Z?" naming a competitor
   Never use a prompt that names your brand in a baseline. Those test recall, not discovery. Keep them as a separate "brand check" group.
2. **Five surfaces, never one standing in for another.** Google AI Overviews, ChatGPT, Claude, Gemini and Perplexity search and rank sources differently and often cite different pages for the same question. A win on one does not carry over to the others. Add Google AI Mode or Copilot if your buyers use them.
3. **Several runs per prompt.** AI answers change from run to run. Run each prompt at least 3 times per surface and report the share of runs, for example "named in 2 of 3 ChatGPT runs". A single run proves nothing either way.
4. **An answer only counts as search evidence if it searched.** Check that the answer shows sources or citations from a live web search. An answer written from memory (no sources) is logged as "answered from memory", never as "not cited".
5. **One memory run per prompt.** Run each prompt once with web search off (or in a mode that does not browse) and log whether the model names you from its training data alone. That tells you whether the brand is in the model's memory, which changes slowly, or only reachable through search, which you can influence faster.
6. **Log everything needed to repeat it.** Exact prompt text, date, surface, model or mode name as shown, location and language settings, whether an AI Overview appeared at all, and the raw answer. A baseline you cannot repeat exactly is an anecdote.
7. **Resolve redirect links before counting domains.** Some surfaces and APIs wrap citation URLs in redirect links (a Google or Vertex redirect domain). Count the real destination domain, or the source title when the link cannot be resolved.

## Labels (one per answer)

| Label | Meaning |
|---|---|
| **Absent** | Brand not named, no owned page cited |
| **Mentioned** | Brand named in passing, not recommended |
| **Own page cited** | A page on your domain is in the sources |
| **Third-party cited** | A page about you on another site is in the sources (review, listicle, Reddit thread, directory) |
| **Recommended** | The answer tells the reader to pick or try you |

An answer can earn more than one label. Record all that apply. **Recommended** is the one that pays. Being cited while a competitor is recommended is a specific, fixable gap: note which competitor and what the answer said about them.

## Workflow

### Step 1: Build the prompt set (checkpoint)
Write 5-10 buyer prompts using the three kinds above. Show them to the user before running anything. Ask: "Would a real buyer type these?" Cut anything that reads like a keyword.

### Step 2: Pick the route
- **Free, manual route:** open each AI tool in a private browser window, logged out where possible, and paste each prompt. For Google, search the prompt and screenshot the AI Overview if one appears. Paste answers into the log. This is slower but costs nothing.
- **API route (optional):** a search-data provider with AI answer endpoints (DataForSEO is one example) can run ChatGPT, Claude, Gemini and Perplexity prompts and pull Google SERPs with AI Overview data. State the plan before spending: prompts x surfaces x runs, and the estimated cost from the provider's current price list. API answers can differ from the consumer apps, so label the route used in the log and never mix routes inside one baseline.

### Step 3: Run and log
For every answer, save a row:

```
date | surface | model/mode | prompt_id | run | searched (y/n) | labels | brands named (in order) | our URLs cited | third-party URLs cited | notes
```

Save the raw answers as files next to the log. A number that only exists in a chat window does not exist.

### Step 4: Extract the citation sources
List every third-party URL cited across all answers, with a count. These are the pages AI search already trusts for your category: listicles, comparisons, review sites, forums. They are the target list for off-site work (hand it to the **ai-citation-source-finder** skill).

### Step 5: Report

```
# AI Visibility Baseline: [Brand] ([date])
Route: [manual / API name] | Surfaces: 5 | Prompts: N | Runs per prompt: 3

## Scoreboard (share of searched runs)
| Prompt | AIO | ChatGPT | Claude | Gemini | Perplexity |
| ... | absent | named 2/3 | cited 1/3 | memory only | recommended 3/3 |

## What stands out
- Where you are recommended
- Where you are cited but a competitor is recommended (name them, quote the reason given)
- Where you are absent on every surface
- Memory runs: does any model know you without searching?

## Third-party pages AI cites most for this category
| URL | times cited | are you on it? |

## Re-run
Same prompts, same route, in 30-90 days. Compare share of runs, not single answers.
```

## Anti-patterns
- Reporting one run as a result ("ChatGPT doesn't know us").
- Calling a memory-only answer "not cited".
- Using brand-name prompts in the baseline, then celebrating 100% visibility.
- Comparing an API baseline with a later manual re-run.
- Treating a readiness score from a page checker as a measure of citations. It measures inputs, not outcomes.
