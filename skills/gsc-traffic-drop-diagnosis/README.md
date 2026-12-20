# GSC Traffic Drop Diagnosis Skill (Free AI SEO Skill)

**Category:** Protect · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The gsc-traffic-drop-diagnosis skill works out what kind of Google Search Console drop you have before anyone touches a page. Plenty of scary charts turn out to be noise, already over, or in a metric that does not pay.

## When to use it

- Impressions or clicks fell and someone wants answers.
- Search Console shows pages as "Crawled, currently not indexed".
- You are wondering if a Google update hit you.

## Rules it follows

- Always pulls 7 days next to 28 days. A drop that looks bad over 28 days can already be flat over the last 7.
- Impressions falling 3x faster than clicks while CTR rises is low-value query noise leaving, not a ranking loss.
- Checks "not indexed" pages against their current URL Inspection status and their internal links before calling them broken. The report can lag.

## Example prompt

> Our Search Console impressions dropped 50% this month. Diagnose it before we change anything.

## What you get back

- A plain-English diagnosis: noise, real loss, CTR loss, site-wide event or seasonal.
- The short list of pages that need work, and the ones to leave alone.
- What to do about not-indexed pages.

## What it needs

Search Console access (an MCP or API connection, CSV exports, or screenshots).

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill gsc-traffic-drop-diagnosis
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `gsc-traffic-drop-diagnosis` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/gsc-traffic-drop-diagnosis` (`/ai-seo-skills:gsc-traffic-drop-diagnosis` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [SEO website redesign: 7 steps, with real traffic data](https://ryandoser.com/seo-website-redesign/)

---

When the diagnosis turns into a to-do list, my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=gsc-traffic-drop-diagnosis) puts the fixes in order and walks you through each one.
