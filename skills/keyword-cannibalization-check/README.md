# Keyword Cannibalization Check Skill (Free AI SEO Skill)

**Category:** Protect · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The keyword-cannibalization-check skill decides whether a new page should exist at all, or whether the topic belongs inside a page you already have. It ships a script that measures verbatim overlap with your existing posts, then checks the live SERP, because a post can own a query from one section with almost no shared text.

## When to use it

- You are about to publish a post on a topic you have covered before.
- Two of your pages trade places for the same query.
- You want to audit a whole blog folder for pages that compete.

## Rules it follows

- 5% overlap ceiling on 10-word runs, with boilerplate excluded.
- If any of your pages already ranks top 20 for the target, that page owns the topic.
- Checks the parent term, because a zero-volume "X vs Y" can sit under a fast-growing "X".

## Example prompt

> Check this draft for cannibalization against my blog folder: drafts/crm-for-agencies.md vs content/blog/

## What you get back

- Top overlapping pages with the shared passages.
- Whether one of your pages already ranks for the target.
- A verdict: NEW PAGE, FOLD IN to a named URL, or MERGE.

## What it needs

Python 3.9+ (standard library only, no installs). A folder of posts or a sitemap URL. A SERP API is optional.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill keyword-cannibalization-check
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `keyword-cannibalization-check` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/keyword-cannibalization-check` (`/ai-seo-skills:keyword-cannibalization-check` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [How to use Claude Code for SEO](https://ryandoser.com/claude-code-seo/)

---

For a full site audit with an ordered fix list and 48 step-by-step fix recipes, see my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=keyword-cannibalization-check).
