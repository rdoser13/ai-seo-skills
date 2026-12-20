# Keyword Research Skill (Free AI SEO Skill)

**Category:** Measure · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The keyword-research skill turns a raw keyword dump into a short list of targets worth writing for. It filters for relevance, classifies intent, scores opportunity and looks at competition at three levels: domain, page and brand. Brand strength matters a lot for AI visibility.

## When to use it

- You exported 500 keywords and need the 25 to 50 that matter.
- You want intent, difficulty and a draft SEO title for each keyword in one table.
- You need a keyword cluster, topical map or competitor gap.

## Rules it follows

- 80% of targets need proven demand (search volume, Search Console impressions, community questions or customer data). The other 20% can be zero-volume bets.
- A zero-volume result means the tool's data has a gap, so the skill checks other demand signals.
- Includes an AI Overview impact read for every target, and hands the shortlist to serp-reality-check.

## Example prompt

> Research keywords for "email marketing for dentists" and give me the top 25 targets.

## What you get back

- A table with keyword, volume, difficulty, CPC, competition, intent, a relevance score and a suggested SEO title.
- Trend direction and an AI Overview impact read before anything gets recommended.

## What it needs

Written for the DataForSEO MCP (pay-as-you-go). The filtering and scoring also work on a CSV export or a pasted list. Fill in your approved topic categories once.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill keyword-research
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `keyword-research` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/keyword-research` (`/ai-seo-skills:keyword-research` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [How to do keyword research in Claude Code](https://ryandoser.com/claude-code-keyword-research/)

---

For keyword research inside a full site audit and fix plan, see my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=keyword-research).
