# AI Visibility Tracker Skill (Free AI SEO Skill)

**Category:** Measure · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The ai-visibility-tracker skill finds out whether ChatGPT, Claude, Gemini, Perplexity and Google AI Overviews name, cite or recommend your brand. It runs real buyer prompts several times on each surface, labels every answer, and saves a baseline you can re-run in 30-90 days.

## When to use it

- You want to know if AI search recommends you or a competitor.
- A client asks "are we showing up in ChatGPT?" and you need answers you can show them.
- You changed your site or got new mentions and want to see if the answers moved.

## Rules it follows

- Five surfaces, and one never stands in for another.
- At least 3 runs per prompt, reported as a share of runs. One answer proves nothing.
- An answer only counts as citation evidence if it actually searched the web. Memory-only answers are logged separately.

## Example prompt

> Run an AI visibility baseline for my bookkeeping firm in Denver. Competitors are Acme Books and LedgerPro.

## What you get back

- A scoreboard of prompts x surfaces: absent, mentioned, cited or recommended, as a share of runs.
- Where you are cited but a competitor gets recommended, with the reason the answer gave.
- The third-party pages AI cites most for your category, ready for the ai-citation-source-finder skill.

## What it needs

Nothing for the manual route: you paste prompts into each AI tool. An AI-answer API (DataForSEO is one option) makes it faster and is optional.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill ai-visibility-tracker
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `ai-visibility-tracker` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/ai-visibility-tracker` (`/ai-seo-skills:ai-visibility-tracker` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [How to track AI visibility (and why one answer is a snapshot)](https://ryandoser.com/how-to-track-ai-visibility/)
- [Free AI Visibility Checker in your browser, no install](https://ryandoser.com/ai-visibility-audit/)

---

Want the scoreboard built into a full audit, with a 60-90 day re-check? That's part of my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=ai-visibility-tracker).
