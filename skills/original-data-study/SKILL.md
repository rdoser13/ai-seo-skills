---
name: original-data-study
description: Plans and runs an original research study or field test that journalists quote and AI answers cite - pre-registered thesis and metrics, a numeric kill bar that can genuinely fail, raw data saved, every published number recomputed by code, a reliability check on the labels, and an overclaim scan on every sentence. Also covers building on someone else's public dataset with honest credit. Use when someone says "original research", "data study", "survey study", "we need linkable assets", "earn backlinks with data", "information gain" or "a study AI will cite". Do NOT use for a normal blog post or for a single chart.
version: 1.0.0
---

# Original Data Study

Original data is one of the few things AI answers cannot get from anyone else, which makes a well-built study worth citing for years. A sloppy one does the reverse: one wrong number in a press pickup costs more trust than the study earned. This skill builds the kind that survives a skeptical reader.

> **[ADD YOUR CONTEXT]**
>
> | Field | Your answer |
> |---|---|
> | Site and where studies will live | e.g. `/research/<slug>/` |
> | Who the study is for (marketers, owners, journalists in X) | |
> | Data you can access (APIs, public datasets, your own product data you may publish) | |
> | Budget cap for data pulls | |
> | Conflicts to disclose (what you sell that relates to the topic) | |
> | Working folder | |

## Non-negotiables
1. **Pre-register before collecting.** Write `PLAN.md` first: the thesis, the metrics (defined so they can fail), the unit of count, the labeling rubric, exclusions, and a numeric **kill bar** covering cost, effort, data stability and a story bar that can genuinely fail. Report what the data says, including a failed hypothesis. If the kill bar stops the study, it can still ship as an honest **field test**, never called a study. Numbers you only thought to compute afterwards are labeled as observations.
2. **Every number comes from saved data, by code.** Save every raw response and page to `raw/`. One build script recomputes every figure from those files, asserts every number the page states, and writes the data file the page reads from. A number that exists only in a chat window or a script's printout does not exist.
3. **Re-check every failure flag live.** Cached data goes stale: a "closed" business may be open, a "not found" may be a matching error. Re-check each flag that drives a headline number against a live source before counting it, and save the re-check.
4. **Reliability check on labels.** Draw a fixed-seed random sample of 50 labels and have a separate model (or a person) re-check them against the source. Require 90% agreement (45 of 50). Below the bar, fix the rubric and re-run, or stop. Publish the agreement figure.
5. **Say who did each check.** If AI agents collected or labeled the data, say so. Never write "I reviewed every result" for agent work.
6. **Disclose conflicts.** If you sell something related to the topic, or an AI model does the labeling and is also being tested, say it in the method section. Keep your own properties and clients out of the metrics.
7. **Verify prior art at the source.** Open every study you cite and check the number yourself. Second-hand figures are often wrong.
8. **Numbers on charts come from data.** Render charts from the data file in code, never type figures into an image.

## Workflow

### Step 0: Qualify (checkpoint)
- **Useful-to-whom test:** which reader uses this, what decision it changes, the headline number you hope to find, and 5 outlets or newsletters that would cite it. If you cannot name them, reshape or cut.
- **Prior-art scan:** what already exists on this question, and what gap does yours fill?
- Write `PLAN.md`. Have a skeptical reviewer (another model or a colleague) attack the plan before collecting anything. Fixing a plan is cheaper than fixing a finished page.

### Step 1: Pilot, then collect
Run a small pilot first (a fraction of the sample). Check the kill bar. Only then scale. Re-pull anything time-sensitive with the same parameters as the original: a changed query explains a changed result.

### Step 2: Label with written rules
Write the rubric before labeling. For text classification, a language model following a written rubric usually beats keyword matching, but it must pass the reliability check. Apply inclusion rules the same way to every item.

### Step 3: Verify
Live re-checks (Non-negotiable 3), the 50-label check (Non-negotiable 4), and a `FINAL-numbers.txt` listing every published figure. Note any figure that has two possible definitions and pick one.

### Step 4: Write it (the overclaim scan, on every sentence)
- **Denominators:** say what a percentage is of ("of recommendations" vs "of businesses"). When a list caps what is possible, state the ceiling.
- **Scope words:** "in this sample" for any rate. No "every", "never", "most" or "X mattered more" unless the data literally covers it and the build script asserts it.
- **One label, one meaning** across charts, legends and text.
- **Dates on every snapshot.**
- **Recomputed vs quoted:** when a figure comes only from another source's write-up, attribute it in the sentence and say so in the method.

### Step 5: Package for citation
- A short summary with the 3-5 headline findings as self-contained sentences (number, scope and date in each).
- A method section a journalist can check in two minutes.
- Downloadable rollups (CSV or JSON) of your own data, and Dataset structured data on the page if your site supports it.
- Charts with a "Data: [source]" line.
- Hand the cited-sources list from **ai-visibility-tracker** and **ai-citation-source-finder** to whoever pitches it.

## Building on someone else's public data
- The angle is yours: lead with your own cuts of the data, a confounder the source missed, and what the reader should do. Title the reader's problem, not the source.
- Credit the source clearly a few times (top, method, charts), without tagging every sentence.
- Do not re-create the source's own charts. Keep charts that show a cut they did not publish.
- Attribute any figure you could not recompute ("[Source] reported...").
- Do not rehost their raw files. Publish your own rollups.

## Output
`PLAN.md`, `raw/`, the build script, `FINAL-numbers.txt`, the reliability check, and the page draft with its data file. Report the kill bar result first, in plain words.
