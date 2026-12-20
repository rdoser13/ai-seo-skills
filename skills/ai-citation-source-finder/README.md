# AI Citation Source Finder Skill (Free AI SEO Skill)

**Category:** Earn · One of [12 free AI SEO skills](https://github.com/rdoser13/ai-seo-skills) by [Ryan Doser](https://ryandoser.com/), MIT licensed. Built and tested in Claude Code. Codex, Grok Build (formerly Cursor), Antigravity and other tools that read the Agent Skills format can load it too.

The ai-citation-source-finder skill finds the third-party pages AI search already trusts for your category (roundups, comparisons, review sites, forum threads) and turns them into a tiered target list with a pitch angle for each. If those pages name a competitor and not you, the AI answer usually does too.

## When to use it

- AI answers recommend a competitor and you want to know why.
- You want off-site mentions that actually feed AI answers.
- You need a digital PR or listicle outreach list with a reason behind every target.

## Rules it follows

- Starts from pages AI actually cited, not from a generic link-building list.
- Skips competitor-owned lists and flags pay-to-play placements.
- Treats "cited but not recommended" as an on-page fix you can often make yourself.

## Example prompt

> Find the pages AI search cites for "best project management software for agencies" and build me a target list.

## What you get back

- A tiered list of cited pages with type, citation count, competitors named, contact route and a pitch angle.
- Cited-but-not-recommended fixes for your own pages.
- A weekly pitch plan.

## What it needs

No account required for the manual route. Works best with a baseline from ai-visibility-tracker.

## Install

One command, for Claude Code, Codex, Grok Build, Antigravity and other agents:

```bash
npx skills add rdoser13/ai-seo-skills --skill ai-citation-source-finder
```

Or install all 12 as a Claude Code plugin: `/plugin marketplace add rdoser13/ai-seo-skills`, then `/plugin install ai-seo-skills@ai-seo-skills`.

Or copy the `ai-citation-source-finder` folder into `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex) or your project's `.cursor/skills/` (Grok Build, formerly Cursor) yourself. Start a new session, then type `/ai-citation-source-finder` (`/ai-seo-skills:ai-citation-source-finder` if you installed the plugin) or describe the job in plain words. Full steps are in the [main README](https://github.com/rdoser13/ai-seo-skills#install-in-30-seconds).

## Learn more

- [Read the full skill (SKILL.md)](SKILL.md)
- [Is AI search pay-to-play? A re-test on 100 buying questions](https://ryandoser.com/research/ai-search-paid-lists/)
- [How to get ChatGPT to recommend your local business](https://ryandoser.com/how-to-get-chatgpt-to-recommend-your-business/)

---

My [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=ai-citation-source-finder) includes an outreach skill and a buyer-question scoreboard that shows whether you get named more often over time.
