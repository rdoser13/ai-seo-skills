# SERP Reality Check Skill (Free AI SEO Skill)

**Category:** Measure · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The serp-reality-check skill kills bad keyword targets before you write. A keyword can pass every volume and difficulty filter and still be wrong, so this skill reads the live Google results and AI Overview and runs seven checks the numbers miss.

## When to use it

- You have a keyword shortlist and want to know which ones are worth a page.
- A keyword looks perfect on paper and you want a second opinion before spending a day on it.
- You suspect an AI Overview is eating the clicks for a query.

## Rules it follows

- Reads what the AI Overview is actually about, beyond the domains it cites. Commercial words can resolve to a news story or a different product.
- Flags queries owned by the vendor's own docs, definitional queries AI answers in full, and SERPs full of agencies when you don't sell agency work.
- Checks the volume curve for hype spikes and checks whether one of your pages already ranks.

## Example prompt

> Reality-check these keywords before I write anything: ai seo services, ai seo strategy, what is ai seo.

## What you get back

- GO, REFRAME or KILL for each keyword, with the failed check and a one-line reason.
- A better target for every REFRAME.
- A short note per keyword: AI Overview subject, top result types, curve shape.

## Example output

Real keywords from my own site's planning, checked during 2026 (US monthly volumes from DataForSEO at the time):

| Keyword | Volume | Verdict | Failed check | Why |
|---|---|---|---|---|
| ai seo services | 1,000 | KILL | Offer match | Page one is agency service pages. That searcher wants to hire an agency. |
| what is ai seo | 320 | KILL | AI absorption | A definitional "what is" query: the kind AI Overviews absorb, and the searcher is still browsing. |
| claude skills | 33,100 | REFRAME | Platform lock | Anthropic's own docs held #2 and #3 and the AI Overview cited them. Target "how to create claude skills" (320) instead, where Reddit and Substack rank. |
| ai agents for social media | 90 | KILL | Entity | The AI Overview was about Moltbook, an AI-only social network in the news, not about tools. |

## What it needs

A way to see the live SERP: any SERP API, or Google in a private window. Volume history helps (Google Trends works for free).

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill serp-reality-check
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `serp-reality-check` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/serp-reality-check` (`/ai-seo-skills:serp-reality-check` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [AI SEO strategy: what gets a brand named by AI](https://ryandoser.com/ai-seo-strategy/)

---

Picking targets is step one. My [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=serp-reality-check) audits the whole site and hands you an ordered fix list with 48 step-by-step recipes.
