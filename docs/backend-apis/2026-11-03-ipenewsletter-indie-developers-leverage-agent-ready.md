---
title: "Indie Developers Have Leverage. Here's How to Use It."
source: "Last Week in Plain English"
date: 2026-11-03
topic: backend-apis
tags: [api-design, coding-agents, idempotency, developer-experience]
link: "https://ipenewsletter.substack.com/p/ai-gave-indie-developers-leverage-how-to-use-it"
gmail_thread: "1a1a0c0619d92780"
---

## Summary

Argues that AI coding agents make "build it ourselves" a real alternative to paid SaaS dependencies, giving small teams leverage over vendors and competitors. The most technical part is a checklist for making a product's data migration easy for AI agents: per-competitor migration guides, headless import/export, dry runs and audits, resumable idempotent jobs, and structured errors. It closes with notes on how AI assistants discover and recommend developer products, plus a short news roundup.

## Key takeaways

- Re-evaluate licensed components and SaaS you pay for; an agent-built replacement can be cheaper and better fit to your needs.
- Expose import/export through documented APIs, a CLI or an MCP server so agents never have to scrape a UI; publish exact CSV formats and field mappings.
- Offer a dry-run endpoint and a post-migration audit that compares source and destination counts and lists failed items.
- Make migrations pausable and retryable: stable external IDs, idempotent upserts, persistent job IDs and checkpoints.
- Return structured errors with a machine-readable code, the affected record and field, a retryable flag and a fix hint instead of a bare 400.
- Roundup item: cleaning HTML (cheerio + node-html-markdown) before sending it to an LLM cut token use by about 90% while keeping tables and code.

## Links

### Bits and bytes

- [Readability (Mozilla)](https://github.com/mozilla/readability) — Mozilla's library that extracts the main article content from a web page, used in the heavier jsdom pipeline that a featured benchmark compared against cheerio plus node-html-markdown. (not read: failed)
- [Malicious Claude Code extension on Cursor planted SSH backdoors](https://www.bleepingcomputer.com/news/security/malicious-claude-code-extension-on-cursor-planted-ssh-backdoors/) — BleepingComputer on a fake extension in Cursor's marketplace, live for about 11 hours, that stole credentials and opened remote access on macOS and Windows. (not read: failed)
- [India's DEPA plan for privacy-preserving AI training data](https://www.artificialintelligence-news.com/news/india-depa-privacy-preserving-ai-training-data/) — Report on India's proposal to have AI developers train inside secure environments that hold the data, with hardware isolation, differential privacy and access controls. (not read: failed)
- [Reddit shifts to a logged-in experience as search traffic dries up](https://techcrunch.com/2026/10/29/as-search-traffic-dries-up-reddit-announces-its-shifting-to-a-logged-in-experience/) — TechCrunch on Reddit losing over a million weekly search referrals to AI answers and testing a login-first site in some markets. (not read: failed)
- [AI Mode research on mentions and citations (SE Ranking)](https://seranking.com/blog/ai-mode-research/) — A study of over 250,000 AI answers finding most sources cited by Google AI Mode appear for only a single day, so mentions are a steadier measure than citations. (not read: failed)
- [Anthropic orders Claude to stop remaking video games](https://www.gamedeveloper.com/programming/anthropic-appears-to-have-ordered-ai-tool-claude-to-stop-remaking-video-games) — Game Developer on a new rule that makes Claude refuse prompts asking it to recreate a specific existing game. (not read: failed)
- [In China, the AI bubble has already burst](https://tribune.com.pk/story/2637032/in-china-the-ai-bubble-has-already-burst) — Report that the AI-heavy STAR50 index fell about 40% since July, wiping out roughly $480 billion, with names like Unitree, MetaX and Moore Threads losing about half their value. (not read: failed)

## Packages and tools

- [cheerio](https://www.npmjs.com/package/cheerio) — Fast HTML parser for Node.js; paired with node-html-markdown it gave the best cost and accuracy balance for cleaning pages before an LLM · area: utilities
- [node-html-markdown](https://www.npmjs.com/package/node-html-markdown) — Converts HTML to Markdown, keeping tables and code blocks in the featured benchmark · area: utilities
- [jsdom](https://www.npmjs.com/package/jsdom) — Browser DOM emulation for Node.js, used in the slower Readability pipeline · area: utilities
- [@mozilla/readability](https://www.npmjs.com/package/@mozilla/readability) — Extracts main article content; about 5.8x slower than the cheerio pipeline in the benchmark · area: utilities
- [SendGrid](https://www.npmjs.com/package/@sendgrid/mail) — Email service the authors chose not to match feature for feature · area: http-networking
- [Mailgun](https://www.mailgun.com) — Email service named alongside SendGrid as a heavier platform · area: http-networking
- [Resend](https://www.npmjs.com/package/resend) — Transactional email API, the category leader in the "alternatives" query the authors tested · area: http-networking
- [Claude Code](https://code.claude.com) — Anthropic's coding agent; a fake extension using its name carried an SSH backdoor · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor whose extension marketplace hosted the malicious build · area: ai-llm

## Worth learning next

- Idempotency keys and upsert patterns for bulk import APIs in Node.js.
- Designing machine-readable error formats (RFC 9457 Problem Details) for APIs used by agents.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/ai-gave-indie-developers-leverage-how-to-use-it
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1a0c0619d92780)
