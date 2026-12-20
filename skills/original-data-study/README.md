# Original Data Study Skill (Free AI SEO Skill)

**Category:** Earn · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The original-data-study skill plans and runs a research study that journalists quote and AI answers cite. Pre-registered thesis, a kill bar that can genuinely fail, raw data saved, every published number recomputed by code, and an overclaim scan on every sentence.

## When to use it

- You want a linkable asset nobody else can copy.
- You have product data, survey data or a public dataset worth analyzing.
- You want to add real information gain to a topic everyone covers.

## Rules it follows

- Write the plan and the kill bar before collecting anything. A study that fails its kill bar ships as a field test, never called a study.
- Every number comes from saved data, by code, with asserts.
- A 50-label reliability check at 90% agreement before any label-based number is used.

## Example prompt

> Plan an original data study on how often AI answers recommend local plumbers that have under 20 Google reviews.

## What you get back

- PLAN.md with thesis, metrics, rubric and kill bar.
- The collection and build steps, the reliability check, and a page draft with headline findings written to be quoted.

## What it needs

Depends on the study. Public data and a spreadsheet are enough for many. Python helps for the build step.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill original-data-study
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `original-data-study` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/original-data-study` (`/ai-seo-skills:original-data-study` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [Original research examples on ryandoser.com](https://ryandoser.com/research/)

---

For the rest of the playbook behind my own AI citations, see my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=original-data-study).
