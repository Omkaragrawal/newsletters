---
title: "The AI Coding Boom Is Turning Into a Security Disaster"
source: "Last Week in Plain English"
date: 2026-05-12
topic: security
tags: [ai-security, ai-generated-code, coding-agents, supply-chain, claude-code]
link: "https://ipenewsletter.substack.com/p/the-ai-coding-boom-is-turning-into"
gmail_thread: "19e1b88657051570"
---

## Summary

A weekly roundup arguing that review and access control have not caught up with agent-speed coding. It covers Anthropic's Code with Claude event (Colossus 1 compute, doubled Claude Code rate limits, and Managed Agents features: multi-agent orchestration, rubric-based Outcomes and "Dreaming" memory), with the engineers' sessions stressing lean context over "infinite" windows. Georgia Tech's Vibe Security Radar traced CVEs to AI-tagged commits and saw them climb from 6 in January to 35 in March, backed by Apiiro and Veracode findings. A wave of AI-native defence followed: the first Five Eyes guidance on agentic AI, ThreatBook's Flocks and SafeSkill, Claude Security in public beta and Codex Security in preview. Tidbits cover a DuckDB-plus-Chroma design, Mythos finding 271 Firefox bugs, ChatGPT as a search starting point, Big Tech capex vs layoffs, anti-bot scraping, Chrome's silent Gemini Nano download, and a pure-CSS scrollytelling library.

## Key takeaways

- Define outcomes, not steps: Managed Agents' Outcomes takes a rubric (text or a markdown file) and lets the agent iterate and self-check up to a set number of rounds (default 3, max 20).
- Context is still scarce: Anthropic's own engineers push CLAUDE.md discipline, targeted tool calls and packaged skills over relying on bigger windows.
- CVEs traced to AI-tool commit markers (co-author trailers, bot identities) rose from 6 to 15 to 35 per month in Q1 2026, and the researchers think the real number is 5 to 10x higher.
- Treat MCP servers and agent skills like npm packages: untrusted by default and audited before deployment.
- Defence for agents is a stack you enforce: scoped credentials, sandboxed execution, runtime policy, behavioural monitoring and human checkpoints for privilege escalation.
- Threat-model-first scanning (map trust boundaries and sensitive data paths, then rank findings against them) gives more relevant results than generic pattern matching.
- Keep a vector store rebuildable: use DuckDB as the source of truth and rebuild the Chroma collection from it each run to avoid upsert logic and drift.

## Links

### Code with Claude

- [Anthropic taps SpaceX compute](https://www.axios.com/2026/05/06/anthropic-spacex-elon-musk-compute) — The Colossus 1 deal adding 300+ MW and lifting rate caps for paid subscribers, read for another note in this batch.
- Managed Agents (multi-agent orchestration, Outcomes, Dreaming) and the "keeping context lean" and "Beyond the Basics with Claude Code" sessions are only linked through tracking redirects in the email.

### AI-generated code security

- [Bad Vibes: AI-Generated Code is Vulnerable, Researchers Warn](https://www.cc.gatech.edu/news/bad-vibes-ai-generated-code-vulnerable-researchers-warn) — Georgia Tech on its Vibe Security Radar, which traces public CVEs back to commits carrying AI-tool markers. (not read: fetch limit)
- [Security Researchers Sound the Alarm on Vulnerabilities in AI-Generated Code](https://infosecurity-magazine.com/news/ai-generated-code-vulnerabilities) — Coverage of the same research and its monthly CVE counts. (not read: fetch limit)
- Apiiro's finding of 322% more privilege-escalation paths and Veracode's 45% vulnerable-code rate across 100+ LLMs are only linked through tracking redirects.

### AI-native defensive tooling

- [CISA and partners release guidance on adopting agentic AI services](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41544ff) — Announcement of the six-agency "Careful Adoption of Agentic AI Services" paper with five risk categories: privilege, design, behaviour, structure and accountability. (not read: fetch limit)
- [Claude Security is now in public beta](https://claude.com/blog/claude-security-public-beta) — Anthropic's codebase scanner that traces data flows across modules, pre-validates findings and proposes patches. (not read: fetch limit)
- [Codex Security now in research preview](https://openai.com/index/codex-security-now-in-research-preview) — OpenAI's scanner that builds a repo threat model first and ranks findings against it. (not read: fetch limit)

### Tidbits

- [Claude Mythos finds 271 Firefox vulnerabilities](https://www.securityweek.com/claude-mythos-finds-271-firefox-vulnerabilities/) — Mozilla fixed 423 security bugs in April after Mythos found 271 high-severity issues, some 15 to 20 years old. (not read: fetch limit)
- [Vanilla Scroll Sky: Pure CSS Scrollytelling Library](https://www.cssscript.com/vanilla-scroll-sky-scrollytelling/) — MIT-licensed sticky image reveals and moving captions using scroll-driven animations, `@scope`, `@layer` and container queries, with no JavaScript. (not read: fetch limit)
- The DuckDB plus ChromaDB project, ChatGPT search survey, Big Tech capex and Cloudflare layoffs, anti-bot scraping write-up and Chrome Gemini Nano reports are only linked through tracking redirects.

## Packages and tools

- [Claude Managed Agents](https://www.anthropic.com/) — Anthropic's hosted agent runtime with multi-agent orchestration, rubric Outcomes and session memory. · area: ai-llm
- [Claude Security](https://claude.com/claude-code-security) — AI codebase vulnerability scanner with inline patches, public beta. · area: security
- [Codex Security](https://openai.com/index/codex-security-now-in-research-preview) — Threat-model-first AI code scanner, research preview. · area: security
- [DuckDB](https://github.com/duckdb/duckdb) — In-process analytical SQL database, used as source of truth beside a vector store. · area: databases-orms
- [Chroma](https://github.com/chroma-core/chroma) — Open-source embedding/vector database. · area: databases-orms
- [FastAPI](https://github.com/fastapi/fastapi) — Python web framework used for the vector-search demo UI. · area: web-frameworks
- [Playwright](https://www.npmjs.com/package/playwright) — Browser automation library mentioned in the scraping write-up. · area: testing
- [Falco](https://github.com/falcosecurity/falco) — Runtime security monitoring, cited as a model for agent runtime security. · area: security

## Worth learning next

- Sandboxing and scoped credentials for coding agents in CI.
- Vetting MCP servers and agent plugins as part of dependency review.
- Threat modelling a Node.js service (trust boundaries, auth assumptions, data paths).

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/the-ai-coding-boom-is-turning-into
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e1b88657051570)
