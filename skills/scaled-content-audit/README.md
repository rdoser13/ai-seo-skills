# Scaled Content Audit Skill (Free AI SEO Skill)

**Category:** Write and ship · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The scaled-content-audit skill checks AI-assisted posts against the rest of your site for scaled-content patterns: duplicated skeletons, repeated heading templates, publish bursts and the same sales pitch on every page. Google's spam policy targets the pattern, not the fact that AI helped write it.

## When to use it

- You publish AI-assisted content regularly.
- You are about to publish your tenth post in the same cluster.
- You want to audit a site for template footprints before they cost you.

## Rules it follows

- Six pass/fail gates, at the page level and the cluster level.
- Reports cluster checks as NOT RUN when it cannot read your other posts, never as passed.
- Any FAIL is a hold.

## Example prompt

> Run a scaled content audit on this draft against my last 30 posts.

## What you get back

- A pass/fail report for each gate, with the evidence.
- The specific passages and headings to change.

## What it needs

No account required. Access to your existing posts (a repo folder, or a sitemap to fetch).

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill scaled-content-audit
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `scaled-content-audit` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/scaled-content-audit` (`/ai-seo-skills:scaled-content-audit` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [Information gain SEO: what 10 research pages actually got me](https://ryandoser.com/information-gain-seo/)

---

For a site-wide audit with an ordered fix list, see my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=scaled-content-audit).
