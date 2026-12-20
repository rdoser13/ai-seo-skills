# SEO Content Strategy Skill (Free AI SEO Skill)

**Category:** Measure · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The seo-content-strategy skill builds a prioritized content plan for any site. It scores topics by intent and conversion probability, maps clusters, and tells you what to publish next. Bottom of the funnel first, because that is the traffic AI answers take last.

## When to use it

- You need to decide what to write next, in order.
- Your blog has 50 posts and no plan.
- You want a content gap analysis against competitors.

## Rules it follows

- Prioritizes by funnel stage and conversion probability, not volume.
- Builds supporting pages before pillar pages.
- Plugs into ai-visibility-tracker and serp-reality-check so the plan targets prompts and SERPs you can actually win.

## Example prompt

> Build a 90-day content plan for my B2B invoicing software. Our buyers are agency owners.

## What you get back

- A prioritized list of posts with content type, funnel stage, target keyword and why it is next.
- Cluster map and a publishing cadence you can keep.

## What it needs

No account required. It asks for your business details in conversation. Keyword data makes it sharper.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill seo-content-strategy
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `seo-content-strategy` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/seo-content-strategy` (`/ai-seo-skills:seo-content-strategy` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [SEO content strategy: why volume is no longer a moat](https://ryandoser.com/seo-content-strategy/)

---

My [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=seo-content-strategy) turns an audit of your site into the pages most worth building next, in order.
