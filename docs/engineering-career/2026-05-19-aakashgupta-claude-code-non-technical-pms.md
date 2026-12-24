---
title: "Claude Code for Non-Technical PMs, with Andre Albuquerque"
source: "Product Growth (Aakash Gupta)"
date: 2026-05-19
topic: engineering-career
tags: [ai-pm, product-management, claude-code, claude-md, multi-agent, ai-prototyping]
link: "https://www.news.aakashg.com/p/claude-code-non-technical-pms"
gmail_thread: "19e3d49bccc29904"
---

## Summary

A podcast write-up with Andre Albuquerque (Builders Camp, 4,000+ students) on how a PM who has never coded can move from Lovable to multi-agent setups in Claude Code. It names three blockers (PMs kept away from building, false "product owner" ownership with its "latency tax", and starting with a project that is too big) and lays out a four-level path: Lovable alone; Lovable plus Claude Code through a shared GitHub repo, with Lovable as visual QA; Claude Code plus Vercel and Cursor for parallel branches; and a "Team Claude Config" of CLAUDE.md, role agents and skills. It ends on "technical empathy": building yourself teaches what engineers mean by "that touches three services".

## Key takeaways

- The "latency tax": a customer insight passing from PRD to design to estimation to sprint takes 2 to 4 weeks; a PM-built prototype collapses that to hours and gives engineering something real to iterate on.
- Lovable-to-Claude Code sync only works one way: start the project in Lovable, connect it to GitHub, then extend in Claude Code; a project begun in Claude Code can't be pulled back into Lovable.
- Agent setup: CLAUDE.md as the team's values and rules (Andre's top rule: call the PM agent first), a PM agent that only routes work ("never do the work yourself"), and agents mirroring real roles (researcher, discovery, designer, engineer reviewer, implementer).
- The 50/50 rule: AI-native teams spend about half their time improving the agent infrastructure and half shipping; when output is bad, fix the missing rule or the agent that made the wrong call, not just the one button.
- Three "anti-slop" skills before building: Jobs to Be Done, an Opportunity Solution Tree (Teresa Torres), and MoSCoW prioritisation; Torres warns AI summaries can miss 20-40% of important detail without humans in the loop.

## Links

- [How to Ship Your First Pull Request as a PM](https://www.news.aakashg.com/p/pm-guide-ship-production) — Earlier guide in the series on getting a PM's first change into production; filed earlier in this repo. (not read: fetch limit)
- [How to build a Team OS in Claude Code (with Hannah Stulberg)](https://www.news.aakashg.com/p/how-to-build-a-team-os-in-claude) — The DoorDash PM's shared-context Team OS, recommended as the team-level version of this setup. (not read: fetch limit)
- [I spent the last week building you a Team OS in Claude Code](https://www.news.aakashg.com/p/team-os-cc) — Aakash's own Team OS build; filed earlier in this repo. (not read: fetch limit)
- [How to Build a Full AI Dev Team in Claude Code (Gabor Meyer)](https://www.news.aakashg.com/p/claude-code-dev-team) — A Google PM's 21-agent setup, the suggested next step after this episode; filed earlier in this repo. (not read: fetch limit)
- [Carl Vellotti Claude Code walkthrough](https://www.news.aakashg.com/p/carl-vellotti-podcast) — The zero-to-confident Claude Code episode suggested for complete beginners. (not read: fetch limit)
- [Continuous discovery with Teresa Torres](https://www.news.aakashg.com/p/teresa-torres-podcast) — Torres on Opportunity Solution Trees and how AI can speed up discovery. (not read: fetch limit)
- [AI product strategy](https://www.news.aakashg.com/p/ai-product-strategy) — The product-strategy keynote argument behind the latency-tax point. (not read: fetch limit)
- Other references (Shopify CEO's GitHub activity, LinkedIn replacing its APM programme with an associate product builder programme, Andre's Team Claude Config repo, the vibe experimentation guide and the n8n/OpenClaw episode) were tracking-only links in the email.

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent; the core of levels 2 to 4. · area: ai-llm
- [Lovable](https://lovable.dev/) — Prompt-to-app builder used as the entry point and later as visual QA. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor; Andre runs Claude Code in its terminal and pastes errors into it to debug. · area: ai-llm
- [Vercel](https://vercel.com/) — Hosting with preview deployments per branch, the bridge from GitHub to users. · area: devops-infra

## Worth learning next

- Writing a CLAUDE.md and role-specific agents for your own team, starting from repeated instructions.
- Git branching and preview deployments as a safe loop for prototypes.

## Source

- Issue on the web: https://www.news.aakashg.com/p/claude-code-non-technical-pms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e3d49bccc29904)
