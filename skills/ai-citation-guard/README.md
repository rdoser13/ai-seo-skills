# AI Citation Guard Skill (Free AI SEO Skill)

**Category:** Protect · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The ai-citation-guard skill is a safety gate you run before editing any page that already ranks or gets cited in AI answers. It finds every passage Google AI Overviews quote from the page, reads the ranking trend, and decides whether the edit can be a re-target or must be additive only.

## When to use it

- You are about to refresh, re-optimize or re-target a live page.
- Someone wants to run an AI humanizer or a rewrite over an old post.
- You plan to change a title, intro or H2s on a page that gets traffic.

## Rules it follows

- Counts every citation on the page. Review pages often get cited for their criticism, not just their praise.
- A cited page is additive only: title, H1, main keyword, H2 order and quoted passages stay byte-identical.
- Decides per page from its position trend, never per batch, and refuses additions that repeat facts the page already states.

## Example prompt

> I want to re-target /blog/email-tools/ at "best email marketing software". Run the citation guard first.

## What you get back

- The page's state (cited, climbing, stalled, wrong target) and a verdict.
- A do-not-touch list with the exact cited passages.
- The closest version of your edit that passes the gate.

## Example output

A real case from my own site, checked during 2026:

```
Page:    /claude-code-social-media/
Plan:    re-target at "ai social media manager" (720/mo)
Found:   cited as source #2 in the AI Overview for "claude social media",
         with Google quoting the page's skill-files passage
Target:  "ai social media manager" page one is Reddit, Zapier, big social
         tools and Meta's own AI page; this page ranks for none of it
Verdict: ADDITIVE ONLY. Title, main keyword, H2s and the quoted passage
         stay byte-identical. Add FAQs worded like live People Also Ask
         questions. Set the updated date, not the publish date.
```

## What it needs

A way to see AI Overviews: a SERP API that returns them, or Google in a private window. Search Console data makes the trend call accurate.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill ai-citation-guard
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `ai-citation-guard` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/ai-citation-guard` (`/ai-seo-skills:ai-citation-guard` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [AI Overview trackers that show which of your pages get cited](https://ryandoser.com/ai-overview-trackers/)

---

My [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=ai-citation-guard) marks pages that already earn traffic or AI citations as protected and never rewrites them, across the whole site.
