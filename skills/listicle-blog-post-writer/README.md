# Listicle Blog Post Writer Skill (Free AI SEO Skill)

**Category:** Write and ship · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The listicle-blog-post-writer skill writes "best X" roundups and "X alternatives" posts in the format AI answers like to quote: per-item cards, at-a-glance tables, a reusable "how to choose" block and an honest sourcing line. Roundups and comparisons are among the pages AI answers cite most, so the format matters.

## When to use it

- You are writing a "best tools for X" or "X alternatives" post.
- Your roundups read templated and you want them to stop.
- You want every pick to carry pricing, a real limitation and a best-for line.

## Rules it follows

- Anti-templating guardrails drawn from public analysis of a big blog's traffic collapse.
- An honest firsthand boundary: what you tested vs what you priced, stated in the same sentence as any recommendation.
- Self-crowning your own product requires a real, post-specific limitation.

## Example prompt

> Write a "best AI meeting note takers" listicle. I've personally used Otter and Fathom.

## What you get back

- A full draft with an at-a-glance table, item cards, a how-to-choose block, a which-to-pick block and FAQs.
- A pre-publish checklist run against the draft.

## What it needs

No account required. Web search helps for live pricing.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill listicle-blog-post-writer
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `listicle-blog-post-writer` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/listicle-blog-post-writer` (`/ai-seo-skills:listicle-blog-post-writer` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [A live example of the format: the best AI SEO tools, ranked](https://ryandoser.com/best-ai-seo-tools/)

---

My [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=listicle-blog-post-writer) includes its own listicle writer inside a full audit-to-fix workflow.
