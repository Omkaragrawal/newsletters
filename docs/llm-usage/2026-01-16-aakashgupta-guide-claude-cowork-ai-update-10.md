---
title: "Your Guide to Claude Cowork: AI Update #10"
source: "Product Growth (Aakash Gupta)"
date: 2026-01-16
topic: llm-usage
tags: [claude-code, ai-agents, computer-use, ai-news, ai-workflow]
link: "https://www.news.aakashg.com/p/claude-cowork"
gmail_thread: "19bc43dcace64460"
---

## Summary

A weekly AI update whose deep dive is Claude Cowork, Anthropic's desktop app that puts the Claude Code agent (same Agent SDK and model, local file access, browser and connectors) behind a task UI for non-programmers. The author shows four uses: mining a folder of podcast transcripts for guests who contradicted each other, guest-prep research, scheduled monitoring of trending AI topics into a spreadsheet, and building slides by driving Keynote. The news section covers Google's Gemini Personal Intelligence and the Apple-Gemini Siri deal, Claude for Healthcare, an open-source computer-use agent, a video-to-action robot world model, DeepSeek's Engram paper and several funding rounds. It closes with notes from a talk on product-led growth.

## Key takeaways

- Cowork is Claude Code repackaged: each chat is a task with Steps, Artifacts and Context panels; it runs inside a local Linux VM on the Mac, works best on local files, and was flaky with browser work and connectors (Calendar failed three times, Google Docs edits landed as suggestions, some sites block bots).
- Good first tasks are repetitive work that still needs judgment; parallel sub-agents over a folder of transcripts produced a contradictions list in about 15 minutes.
- Taxonomy plus BM25 can replace embeddings for precise matching: index each item's full category path as tokens, and rarer, more specific path tokens rank direct matches first.
- DeepSeek's Engram adds a constant-time "conditional memory" lookup beside MoE compute; the author cites long-context retrieval rising from 84.2 to 97.0 and BBH reasoning up 5.0 points at 27B parameters.
- Spec-only libraries are a new pattern: ship a spec, language-agnostic tests and a prompt, and let a coding agent implement it per language; it suits small utilities, not complex foundations.
- PLG advice: find the broken funnel layer by benchmarking, work at most one or two layers below it, and note hybrid seat-plus-usage pricing went from almost none of SaaS in 2018 to 55% in 2024.

## Links

### Intro and Claude Code use cases

- [How to use Claude Code like a pro (AI Update #9)](https://www.news.aakashg.com/p/how-to-use-claude-code-like-a-pro) — Last week's update on Claude Code's new features and non-coding uses; body is paywalled. (not read: paywall)
- [Custom MRI scan viewer built with Claude Code](https://x.com/tobi/status/2010438500609663110) — Shopify's CEO building a viewer for his own MRI scan. (not read: failed)
- [Claude Code analysing a DNA file](https://x.com/skirano/status/2007540021536993712) — A founder having Claude Code analyse their genome data. (not read: failed)
- [Personal daily briefs from inbox, texts and calendar](https://x.com/linuz90/status/2008123587132309749) — Claude Code pulling mail, messages, calendar and to-dos into one daily brief. (not read: failed)
- [Processing shopping returns](https://x.com/corbtt/status/2009003003630735616) — Claude Code handling online returns. (not read: failed)
- [Ordering DoorDash](https://x.com/rileybrown/status/1989901493991068076) — Claude Code placing a food order. (not read: failed)
- [Composing music](https://x.com/minimaxir/status/2005779586676842646) — Claude Code used to write music. (not read: failed)
- [Managing personal finances](https://x.com/mollycantillon/status/2008918474006122936) — Claude Code used for personal finance work. (not read: failed)
- [Growing plants](https://x.com/d33v33d0/status/2006221407340867881) — Claude Code controlling a grow setup. (not read: failed)
- [Claude Biodome](https://autoncorp.com/biodome/) — Live dashboard where Claude reads sensors (air and leaf temperature, humidity, VPD, soil moisture, CO2) and drives a grow light, heat mat, fans, pump and humidifier for a tomato plant.
- [Cowork built in about 10 days](https://x.com/bcherny/status/2010809450844831752) — The Claude Code lead on how Cowork came together. (not read: failed)
- [Cowork launch announcement](https://x.com/claudeai/status/2010805682434666759) — Anthropic's launch post for Cowork. (not read: failed)

### News

- [Google on Personal Intelligence](https://x.com/Google/status/2011473056921706852) — Google's announcement post. (not read: failed)
- [What the Apple-Google Gemini Siri deal means](https://www.theverge.com/ai-artificial-intelligence/860989/apple-google-gemini-siri-ai-deal-what-it-means) — Analysis of Apple picking Gemini for the next Siri. (not read: failed)
- [Josh Woodward's tire-shop story](https://x.com/joshwoodward/status/2011471375521710130) — Example of Gemini using Photos and Gmail to pick tyres and find a licence plate. (not read: failed)
- [Sundar Pichai on Personal Intelligence](https://x.com/sundarpichai/status/2011475851670667356) — CEO post on the launch. (not read: failed)
- [Anthropic announces Claude for Healthcare](https://techcrunch.com/2026/01/12/anthropic-announces-claude-for-healthcare-following-openais-chatgpt-health-reveal/) — Tools for providers, payers and patients with connectors to the CMS Coverage Database, ICD-10, the NPI registry and PubMed for tasks like prior authorisation, plus device health-data sync excluded from training.
- [Openwork open-source computer-use agent](https://x.com/_orcaman/status/2011492458023305394) — MIT-licensed agent, bring-your-own model and key, claimed 4x faster than Claude for Chrome. (not read: failed)
- [1X world model](https://www.1x.tech/discover/world-model-self-learning) — NEO robot plans by generating a short video from a prompt and frame, then an inverse dynamics model extracts actions; 14B video backbone trained on 900 hours of human video plus 70 hours of robot data, about 11 seconds per 5-second rollout, and best-of-8 sampling raised one task's success from 30% to 45%.
- [Fidji Simo on the Thinking Machines hires](https://x.com/fidjissimo/status/2011592010881446116) — OpenAI's announcement that three Thinking Machines leaders returned. (not read: failed)
- [DeepSeek Engram](https://github.com/deepseek-ai/Engram) — Modernised N-gram embeddings as constant-time conditional memory beside MoE; Engram-27B beat matched MoE baselines on knowledge, reasoning, code and maths, and its deterministic addressing lets big tables live in host memory.

### Resources

- [Semantic search without embeddings](https://softwaredoug.com/blog/2026/01/08/semantic-search-without-embeddings) — A managed taxonomy indexed as category-path tokens in plain BM25 gives similarity ranking and include/exclude rules; LLMs make the taxonomy cheap to build and maintain.
- [Building effective agent design](https://x.com/RLanceMartin/status/2009683038272401719) — Thread on agent design patterns. (not read: failed)
- [A software library with no code](https://www.dbreunig.com/2026/01/08/a-software-library-with-no-code.html) — whenwords ships only a spec, tests and a prompt for agents to implement relative-time formatting in any language; complex foundations still need real code and community.
- [How to build AI evals in 2026](https://youtu.be/J7N9FMouSKg) — The Hamel Husain and Shreya Shankar eval walkthrough. (not read: failed)
- [Marc Andreessen on AI pricing models](https://youtu.be/xRh2sVcNXQ8) — Interview segment on how AI products will be priced. (not read: failed)

### New tools

- [remio](https://www.remio.ai/) — Desktop AI agent for Windows and Apple-silicon Macs that turns your files, meetings, mail and research into reports, decks and spreadsheets.
- [Atlas](https://atlas.co/) — Browser-based GIS with an AI agent for maps, spatial analysis, live data and dashboards.

### Market

- [Skild AI hits $14B valuation](https://techcrunch.com/2026/01/14/robotic-software-maker-skild-ai-hits-14b-valuation/) — $1.4B Series C led by SoftBank for general-purpose robot software, more than triple its valuation seven months earlier.
- [a16z raises $15 billion](https://www.reuters.com/business/andreessen-horowitz-raises-15-billion-across-five-funds-tech-startup-investments-2026-01-09/) — The firm's largest raise, across five funds. (not read: failed)
- [LMArena lands $1.7B valuation](https://techcrunch.com/2026/01/06/lmarena-lands-1-7b-valuation-four-months-after-launching-its-product/) — $150M Series A for the crowdsourced model leaderboard; its evaluations product hit a $30M revenue run rate within four months of launch.

### Cowork deep dive and PLG

- [Cowork's Linux environment](https://gist.github.com/simonw/35732f187edbe4fbd0bf976d013f22c8) — Notes on Cowork's sandbox: Ubuntu 22.04 ARM64 with bubblewrap and seccomp, proxied network, bind-mounted outputs, uploads and skills, and a Hyper-V VM on Windows.
- [How Linear grows](https://www.news.aakashg.com/p/how-linear-grows) — Deep dive on Linear's growth; free part covers its history, 18,000+ paying customers and profitability since 2021. (not read: paywall)
- [How Canva grows](https://www.news.aakashg.com/p/how-canva-grows) — Canva's engagement flywheel and PLG tactics at $1B ARR and 125M+ MAU; details paywalled. (not read: paywall)
- [Product-led growth talk](https://youtu.be/fXrzBfZk5zo) — The author's conference talk on the seven PLG layers. (not read: failed)

## Packages and tools

- [Claude Cowork](https://x.com/claudeai/status/2010805682434666759) — Anthropic's desktop agent (Mac, Max plan at launch) that runs the Claude Code agent on local folders with a task UI · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent that Cowork is built on · area: ai-llm
- [Engram](https://github.com/deepseek-ai/Engram) — DeepSeek's conditional-memory module and paper code · area: ai-llm
- [remio](https://www.remio.ai/) — Desktop knowledge-work agent · area: ai-llm
- [Atlas](https://atlas.co/) — Browser GIS with an AI agent · area: utilities

## Worth learning next

- Try an agent on a local folder of your own notes (contradictions, gaps, summaries) to see where file-based agents beat chat.
- BM25 over taxonomy paths vs vector search for a product or document catalogue, and how to combine them.

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-cowork
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc43dcace64460)
