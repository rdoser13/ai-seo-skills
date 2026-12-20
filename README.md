# AI SEO Skills: 12 Free AI Search Skills for Claude Code, Codex and Cursor (Grok Build)

[![GitHub stars](https://img.shields.io/github/stars/rdoser13/ai-seo-skills?style=flat&logo=github)](https://github.com/rdoser13/ai-seo-skills/stargazers) [![Agent Skills](https://img.shields.io/badge/format-SKILL.md%20(Agent%20Skills)-2563eb)](https://agentskills.io) [![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757)](#install-in-30-seconds) [![License: MIT](https://img.shields.io/badge/license-MIT-16a34a)](LICENSE)

**Free AI SEO and GEO skills built around one rule: don't break the pages AI search already cites.** They check a page for AI Overview citations before you edit it, kill keyword targets that can never win, and measure whether ChatGPT, Gemini, Perplexity, Claude and Google's AI Overviews actually recommend you. Each one is a plain markdown skill in the [Agent Skills format](https://code.claude.com/docs/en/skills), so Claude Code, OpenAI's Codex, Grok Build (formerly Cursor), Google's Antigravity and other tools that read skill folders can load it.

These skills come from the rules I run on my own site and on client sites. Between March and July 2026, [ryandoser.com](https://ryandoser.com) picked up about 12.1K citations in answers from Microsoft Copilot and its partners, starting from zero, measured in Bing Webmaster Tools:

![Bing Webmaster Tools AI Performance for ryandoser.com: 12.1K total citations from Microsoft Copilot and partners, March to July 2026](assets/proof-bing-ai.png)

*Screenshot: Bing Webmaster Tools, AI Performance, March to July 2026. Repo last updated December 2026.*

Jump to: [Install](#install-in-30-seconds) · [Example output](#example-output) · [The 12 skills](#the-12-ai-seo-skills) · [FAQ](#ai-seo-skills-faq)

## At a glance

| Detail | Answer |
|---|---|
| Skills | 12, grouped as Measure, Protect, Write and ship, Earn |
| Cost | Free, MIT license |
| Works in | Built and tested in Claude Code. Codex, Grok Build (formerly Cursor) and Antigravity read the same `SKILL.md` format |
| Accounts needed | None. Every skill can run without a paid account. A search-data API such as DataForSEO, or a Search Console connection, makes some of them faster |
| Scripts | 2 (Python 3.9+, standard library only, no installs) |
| Install | One command: Claude Code plugin, Codex plugin or `npx skills add` |

## Why only 12?

The big SEO skill packs are encyclopedias: technical audits, schema generators, E-E-A-T checklists and a 0-100 "AI readiness" score. That ground is well covered. If you want the biggest pack, [AgriciDaniel's claude-seo](https://github.com/AgriciDaniel/claude-seo) is where most people start, and it works fine next to this one.

These 12 focus on the judgment calls that cost real traffic when you get them wrong:

- **Measuring real answers.** `ai-visibility-tracker` runs buyer prompts across five AI surfaces, several times each, and records who gets named and cited.
- **Not breaking what already works.** `ai-citation-guard` checks whether Google's AI Overviews cite a page before you edit it, and lists the exact passages to leave alone.
- **Killing bad targets early.** `serp-reality-check` catches the keywords that pass every number and still lose: the AI Overview is about a different entity, the vendor's docs own the query, or the searcher wants something you don't sell.
- **Reading Search Console honestly.** `gsc-traffic-drop-diagnosis` separates a real ranking loss from impression noise before anyone panics.

## Install in 30 seconds

**Claude Code** (as a plugin, inside a Claude Code session):

```
/plugin marketplace add rdoser13/ai-seo-skills
/plugin install ai-seo-skills@ai-seo-skills
```

Plugin skills are namespaced, so you call them as `/ai-seo-skills:serp-reality-check`, or just describe the job in plain words. `/plugin update` pulls new versions.

**Any agent** (Claude Code, Codex, Grok Build, Antigravity and others), with the open-source [`skills` CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add rdoser13/ai-seo-skills                            # all 12
npx skills add rdoser13/ai-seo-skills --skill serp-reality-check # just one
npx skills add rdoser13/ai-seo-skills --list                     # see them first
```

**Codex** (as a plugin):

```bash
codex plugin marketplace add rdoser13/ai-seo-skills
codex plugin add ai-seo-skills@ai-seo-skills
```

**Or by hand:**

```bash
git clone https://github.com/rdoser13/ai-seo-skills.git
mkdir -p ~/.claude/skills
cp -R ai-seo-skills/skills/* ~/.claude/skills/

# Codex: ~/.agents/skills/ instead.
# One project only: <project>/.claude/skills/ (Claude Code), <project>/.agents/skills/ (Codex)
# or <project>/.cursor/skills/ (Grok Build, formerly Cursor)
```

Start a new session and run `/skills` to confirm they loaded. Each skill must stay **its own folder with a `SKILL.md` inside**, because the folder name becomes the command (`ai-citation-guard/SKILL.md` gives you `/ai-citation-guard`). If you see a single loose `SKILL.md` in your skills folder, the folders got flattened. Copy again with the command above.

**Try one first:** install `serp-reality-check` and give it the keywords you were about to write for:

> Reality-check these keywords before I write anything: [keyword 1], [keyword 2], [keyword 3]

If one of these saves you from a bad page or a bad edit, star the repo so you can find the updates.

## Example output

This is what `serp-reality-check` returns. These are real keywords from my own site's planning, checked during 2026 (US monthly volumes from DataForSEO at the time):

| Keyword | Volume | Verdict | Failed check | Why |
|---|---|---|---|---|
| ai seo services | 1,000 | KILL | Offer match | Page one is agency service pages. That searcher wants to hire an agency. |
| what is ai seo | 320 | KILL | AI absorption | A definitional "what is" query: the kind AI Overviews absorb, and the searcher is still browsing. |
| claude skills | 33,100 | REFRAME | Platform lock | Anthropic's own docs held #2 and #3 and the AI Overview cited them. Target "how to create claude skills" (320) instead, where Reddit and Substack rank. |
| ai agents for social media | 90 | KILL | Entity | The AI Overview was about Moltbook, an AI-only social network in the news, not about tools. |

And here is `ai-citation-guard` on a real page of mine:

```
Page:    /claude-code-social-media/
Plan:    re-target at "ai social media manager" (720/mo)
Found:   cited as source #2 in the AI Overview for "claude social media",
         with Google quoting the page's skill-files passage
Verdict: ADDITIVE ONLY. Title, main keyword, H2s and the quoted passage
         stay byte-identical. Add FAQs worded like live People Also Ask questions.
```

More examples are in each skill's README.

## The 12 AI SEO skills

### Measure

| Skill | What it solves | Guide |
|---|---|---|
| [`ai-visibility-tracker`](skills/ai-visibility-tracker/) | Does ChatGPT, Claude, Gemini, Perplexity or Google's AI Overview name, cite or recommend you? A repeatable baseline across five surfaces. | [How to track AI visibility](https://ryandoser.com/how-to-track-ai-visibility/) |
| [`serp-reality-check`](skills/serp-reality-check/) | Seven checks on the live SERP that kill bad keyword targets before you write. GO, REFRAME or KILL. | [AI SEO strategy](https://ryandoser.com/ai-seo-strategy/) |
| [`keyword-research`](skills/keyword-research/) | Turns a raw keyword export into 25-50 real targets, with intent, competition and an AI Overview read. | [Keyword research in Claude Code](https://ryandoser.com/claude-code-keyword-research/) |
| [`seo-content-strategy`](skills/seo-content-strategy/) | Turns approved targets into a publishing order: bottom-of-funnel pages first, skipping topics AI answers already swallow. | [SEO content strategy](https://ryandoser.com/seo-content-strategy/) |

### Protect

| Skill | What it solves | Guide |
|---|---|---|
| [`ai-citation-guard`](skills/ai-citation-guard/) | Run before editing a live page: finds every passage AI Overviews cite and decides if the edit must be additive only. | [AI Overview trackers](https://ryandoser.com/ai-overview-trackers/) |
| [`keyword-cannibalization-check`](skills/keyword-cannibalization-check/) | New page, fold into an existing one, or merge? Overlap script plus a live SERP check. Ships `overlap_check.py`. | [Claude Code for SEO](https://ryandoser.com/claude-code-seo/) |
| [`gsc-traffic-drop-diagnosis`](skills/gsc-traffic-drop-diagnosis/) | Real ranking loss or reporting noise? 7-day vs 28-day, clicks vs impressions, and a live check on "not indexed" pages before anyone rewrites them. | [SEO website redesign with real traffic data](https://ryandoser.com/seo-website-redesign/) |

### Write and ship

| Skill | What it solves | Guide |
|---|---|---|
| [`listicle-blog-post-writer`](skills/listicle-blog-post-writer/) | "Best X" and "X alternatives" posts in the format AI answers quote, without the template footprint. | [Example: best AI SEO tools](https://ryandoser.com/best-ai-seo-tools/) |
| [`post-publish-seo-check`](skills/post-publish-seo-check/) | A fresh-eyes pass on a live page: script checks, citable sentences, demand gaps, inbound links. Ships `page_check.py`. | [Free AI SEO tools](https://ryandoser.com/free-ai-seo-tools/) |
| [`scaled-content-audit`](skills/scaled-content-audit/) | Catches scaled-content footprints across a site: duplicated skeletons, repeated templates, publish bursts, the same pitch everywhere. | [Information gain SEO](https://ryandoser.com/information-gain-seo/) |

### Earn

| Skill | What it solves | Guide |
|---|---|---|
| [`ai-citation-source-finder`](skills/ai-citation-source-finder/) | The third-party pages AI already cites for your category, tiered, with a pitch angle for each. | [Is AI search pay-to-play?](https://ryandoser.com/research/ai-search-paid-lists/) |
| [`original-data-study`](skills/original-data-study/) | A research study journalists quote and AI cites: pre-registered, every number recomputed by code. | [Original research examples](https://ryandoser.com/research/) |

## How they work together

1. **Baseline.** `ai-visibility-tracker` shows where AI search names you, where it recommends a competitor, and which third-party pages it trusts.
2. **Pick targets.** `keyword-research` builds the list, `serp-reality-check` kills the ones that can't pay, `keyword-cannibalization-check` stops you competing with yourself, and `seo-content-strategy` puts the rest in order.
3. **Ship and protect.** Write (for example with `listicle-blog-post-writer`), run `post-publish-seo-check` once it's live, `scaled-content-audit` before the cluster gets crowded, and `ai-citation-guard` before you ever edit a page that ranks.
4. **Earn mentions.** `ai-citation-source-finder` turns the baseline's cited pages into outreach targets. `original-data-study` gives them a reason to cite you.
5. **Re-check.** Re-run the baseline in 30-90 days. `gsc-traffic-drop-diagnosis` when a chart looks scary.

## What I left out on purpose

Some of the most popular AI SEO advice does very little, and Google says so. Its own [guide to optimizing for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) lists things you can ignore for Google Search, including:

> "You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search (including its generative AI capabilities), as Google Search itself doesn't use them."

The same page says there is no requirement to "chunk" content into tiny pieces, no need to rewrite content just for AI, that seeking inauthentic mentions "isn't as helpful as it might seem", and that structured data isn't required for AI search (though it still helps with rich results). So this repo skips llms.txt, chunking and schema generators.

That doesn't make them worthless. Structured data still earns rich results, other AI tools may read an llms.txt, and clients still ask for both. They are one-time setup jobs, not the judgment calls these 12 skills are for. My free [llms.txt generator](https://ryandoser.com/llms-txt-generator/) makes one in a minute, and the [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=left-out) covers llms.txt and schema as part of a full site setup. Just don't expect Google rankings from either one. More on this in [4 AI search myths that cost you money](https://ryandoser.com/ai-search-myths/) and [GEO vs SEO: what still works](https://ryandoser.com/geo-vs-seo/).

## Free browser tools (no install)

If you'd rather click than install:

- [AI Visibility Checker](https://ryandoser.com/ai-visibility-audit/): can AI find and trust your site?
- [AI Agent Readiness Checker](https://ryandoser.com/ai-agent-readiness-checker/): can AI agents read and use your site?
- [llms.txt Generator and Validator](https://ryandoser.com/llms-txt-generator/)
- [All my free AI SEO tools](https://ryandoser.com/free-ai-seo-tools/)

## Free AI SEO skills vs the AI SEO System

These 12 skills each do one job, and you decide what to run and in what order. The [AI SEO System](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=readme-compare) audits your site, puts the fixes in order and walks you through each one, making the edits itself if your site lives in code. It's the same playbook I run on my own site, written down for your AI tool to run.

| | Free AI SEO Skills (this repo) | AI SEO System |
|---|---|---|
| Price | Free | $199 one-time, lifetime updates |
| What it is | 12 standalone skills | 17 skills built around one audit (keyword research, content strategy, page and listicle writing, refreshes, technical SEO, competitor teardowns, Google Business Profile, outreach and more) + 48 step-by-step fix recipes |
| Includes these 12? | n/a | No. It has its own versions of some (keyword research, content strategy, listicles, scaled-content checks), and builds the protect and measure steps into its audit and re-check |
| Site audit | No | Yes: reads your site, audits it and gives a fix list in order |
| Fixes | You decide what to change | Walks you through each fix, and makes the edits if your site lives in code |
| Protects pages that already rank | `ai-citation-guard`, run by hand | Built into the audit: protected pages are never rewritten |
| AI visibility | `ai-visibility-tracker`, run by hand | Buyer-question scoreboard plus a 60-90 day re-check |
| Who it's for | Marketers and SEOs who want individual tools | Owners and marketers who want the full process, no SEO experience needed |
| Runs in | Claude Code, Codex, Grok Build (Cursor), Antigravity | Claude Code, Codex, Grok Build (Cursor), Antigravity |

[See what's inside the AI SEO System ($199)](https://seo.ryandoser.com/?utm_source=github&utm_medium=referral&utm_campaign=ai-seo-skills&utm_content=readme-compare-cta)

## AI SEO skills FAQ

### What are AI SEO skills?

AI SEO skills are instruction files that teach an AI agent an SEO or AI search workflow. Each skill is a folder with a `SKILL.md` file whose description tells the agent when to use it. When your request matches, the agent loads the file and follows its steps, checks and output format. Unlike a prompt you paste in, you don't have to remember it: the agent picks it up on its own.

### Are these AI SEO skills free?

Yes. All 12 are free under the MIT license, including for client work. What can cost money is the AI tool you run them in, and optional data sources such as a SERP API. Every skill can run without paid data.

### Do these skills work outside Claude Code?

Yes. They are plain markdown in the Agent Skills format, which Codex, Grok Build (formerly Cursor), Antigravity and other agents that read skill folders also support. Built and tested in Claude Code. If something breaks in another tool, open an issue and I'll fix it. In a chat app without skill support, you can paste a `SKILL.md` into the conversation.

### What's the difference between SEO skills and GEO skills?

SEO skills target rankings in Google's results. GEO (generative engine optimization) skills target being named and cited inside AI answers from ChatGPT, Perplexity, Gemini, Claude and Google's AI Overviews. In practice they overlap: AI answers lean heavily on pages that rank and on what other sites say about you, so this repo covers both.

### Do I need DataForSEO or another paid API?

No. Skills that need search data say so and give a free route, usually Google in a private window, Google Trends or a Search Console export. A search-data API such as DataForSEO makes the measurement skills faster and easier to repeat, and the skills tell you to estimate the cost before running anything.

### What other SEO skills on GitHub are worth using?

For the biggest all-in-one pack, start with [claude-seo](https://github.com/AgriciDaniel/claude-seo). For general marketing skills (anti-slop, CRO, landing pages), my other repo [free-claude-skills](https://github.com/rdoser13/free-claude-skills) has 16 more. There's a longer comparison in my list of the [best free Claude skill repos on GitHub](https://ryandoser.com/best-free-claude-skill-repos/), and if you want live SEO data inside your agent, see the [best SEO MCP servers](https://ryandoser.com/best-seo-mcp-servers/).

## Learn more

- [8 Claude skills for SEO](https://ryandoser.com/claude-skills-for-seo/)
- [How to rank in ChatGPT](https://ryandoser.com/how-to-rank-in-chatgpt/)
- [How to use GitHub as a non-coder](https://ryandoser.com/how-to-use-github/)

## About the author

[Ryan Doser](https://ryandoser.com) is an AI-first marketer who runs SEO and AI search work for his own site and for clients, using the AI systems he teaches. He makes AI and marketing tutorials for 42K+ subscribers on [YouTube](https://www.youtube.com/@RyanDoserAI) and writes a weekly AI marketing newsletter for 10,000+ subscribers.

- Website: [ryandoser.com](https://ryandoser.com)
- YouTube: [@RyanDoserAI](https://www.youtube.com/@RyanDoserAI)
- LinkedIn: [Ryan Doser](https://www.linkedin.com/in/ryan-doser-ai-marketing/)
- X: [@ryan_doser13](https://x.com/ryan_doser13)

Found a bug or want a skill improved? [Open an issue](https://github.com/rdoser13/ai-seo-skills/issues).

## License

MIT. Use them commercially, modify them, ship them in your own work. Keep the license notice. Credit is welcome but optional.
