# Post-Publish SEO Check Skill (Free AI SEO Skill)

**Category:** Write and ship · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The post-publish-seo-check skill is a fresh-eyes pass on a page that just went live. A bundled script checks the measurable things on the live URL, then the skill does the judgment checks a script cannot: citable sentences, answer-first openings, demand gaps and restated conclusions.

## When to use it

- You just published a post or page.
- You want to know if a page is set up to be quoted by AI answers.
- You need a quick on-page SEO review of any URL.

## Rules it follows

- Script first: title and meta length, canonical, robots, H1, JSON-LD, keyword placement, FAQ answer lengths, paragraph bloat, repeated figures, links, alt text.
- Key claims must work as self-contained sentences, with the number and source in the same sentence.
- Fix, don't rewrite. Pages already cited go through ai-citation-guard first.

## Example prompt

> Run a post-publish check on https://example.com/blog/crm-for-agencies/ for the keyword "crm for agencies".

## What you get back

- Every script flag, fixed or explained.
- A ranked fix list with the exact new text.
- Inbound internal links to add from your existing pages.

## Example output

Real `page_check.py` output on one of my own posts (trimmed):

```
== BASICS https://ryandoser.com/how-to-track-ai-visibility/ -> HTTP 200
title (53 chars): How to Track AI Visibility in ChatGPT (Stop Guessing)
meta description (138 chars): One AI answer is a snapshot. ...
JSON-LD types: ['BlogPosting', 'BreadcrumbList', 'FAQPage', ...]

== KEYWORD 'track ai visibility'
ok title / ok H1 / !! first paragraph / ok meta description / ok URL

== FAQ
FAQ answer paragraph lengths: [67, 58, 96, 69, 12, 34, 54, 113]   !! 3 outside 25-90 words

== BLOAT
!! section 'How to Track AI Visibility FAQs' has 577 words (cap 450)
!! 2 paragraphs over 70 words
```

The script flags. The skill then decides which flags matter and writes the fixes.

## What it needs

Python 3.9+ (standard library only, no installs). Keyword data is optional.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill post-publish-seo-check
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `post-publish-seo-check` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/post-publish-seo-check` (`/ai-seo-skills:post-publish-seo-check` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [Free AI SEO tools to check any page in your browser](https://ryandoser.com/free-ai-seo-tools/)

---

One page at a time is fine. For the whole site, my [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=post-publish-seo-check) runs the audit and the fixes.
