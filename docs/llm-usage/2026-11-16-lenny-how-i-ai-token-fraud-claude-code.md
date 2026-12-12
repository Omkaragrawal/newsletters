---
title: "How I AI: Fable 5.2 Review + How I fight token fraud as a solo founder + Building a Claude Code family OS"
source: "Lenny's Newsletter (How I AI)"
date: 2026-11-16
topic: llm-usage
tags: [claude-code, context-management, abuse-prevention, mcp, model-evaluation]
link: "https://www.lennysnewsletter.com/p/how-i-ai-fable-52-review-how-i-fight"
gmail_thread: "1a1e51e94f3f196b"
---

## Summary

A weekly roundup of three How I AI podcast episodes. One shows a Claude Code + Obsidian setup that keeps durable context in inspectable Markdown files instead of long chats. Another covers how an AI SaaS lost tens of thousands of dollars to token fraud and the defences built against it. The third is a hands-on review of a new Claude model across creative and engineering tasks.

## Key takeaways

- Persistent Markdown memory beats long chats because context can be inspected, corrected and reused; a custom linter stops agents bloating shared files.
- Ask the agent what context it needs before feeding it data; start fresh or inspect its reasoning when it drifts, before bad facts reach memory files.
- Token fraud patterns in AI products: farmed free trials, resold promo codes, card testing, product relays, and custom MCP connections abused as a 24/7 compute worker.
- Defences: drop free trials and promo codes, allow-list MCP hosts and block free tunnels, geo-blocking at the edge, track spend in dollars not requests, and classify suspicious sessions with a cheap model, then ban or silently downgrade to a cheaper model.
- Give AI support agents hard rules so they cannot restore banned accounts or hand out promo codes.
- Reviewer's model split: one model as default for most coding, a newer model for larger-scope or more creative tasks, and strong design direction needed for UI work.

## Links

### Claude Code + Obsidian: a family's AI brain

- [Claude Code and Obsidian: Scott Farrar's Household Brain](https://www.chatprd.ai/how-i-ai/claude-code-and-obsidian-scott-farrar-s-household-brain) — Episode write-up: Claude Code reads and updates Markdown files in Obsidian holding appliance details, warranties, insurance questions and to-do lists, so new sessions start with context, while the human stays responsible for decisions and keeps checking the output.
- [Create a Live Household Dashboard with Claude and DAKboard](https://www.chatprd.ai/how-i-ai/workflows/create-a-live-household-dashboard-with-claude-and-dakboard) — Runbook for a script that pulls to-dos, trips and recent wins from the Markdown knowledge base into a privately hosted web page shown on a DAKboard wall display, keeping finances and other sensitive details off it.
- [Manage a Household Project Using an AI Knowledge Base](https://www.chatprd.ai/how-i-ai/workflows/manage-a-household-project-using-an-ai-knowledge-base) — Runbook that uses a Markdown project file as Claude's memory for a task such as comparing car insurance quotes: find the next blocking step, draft questions and an email, update the checklist, and review before acting.
- [Build a Household Knowledge Base with Claude and Obsidian](https://www.chatprd.ai/how-i-ai/workflows/build-a-household-knowledge-base-with-claude-and-obsidian) — Runbook for having Claude Code sort raw inputs like appliance photos into topic-based Markdown files reviewed in Obsidian, with clear maintenance rules and a test that a fresh session can retrieve the facts.

### How I fight token fraud as a solo founder

- [Token Fraud Is Eating AI Margins. Here's How Claire Vo Is Fighting It](https://www.chatprd.ai/how-i-ai/token-fraud-is-eating-ai-margins-here-s-how-claire-vo-is-fighting-it) — Episode write-up: trial farming, promo-code resale, card abuse and resellers cost a bootstrapped AI product tens of thousands of dollars; the response was ending free trials and layering dollar-based spend caps, a model allowlist, Stripe Radar, Vercel BotID, firewall rules and AI-assisted abuse review, at some cost to real customers.
- [Detect Automated Abuse on AI Routes with Vercel BotID](https://www.chatprd.ai/how-i-ai/workflows/detect-automated-abuse-ai-routes-botid) — Runbook for calling `checkBotId()` before the model call on an expensive chat route, starting in observation mode, reviewing false positives, then blocking, while keeping normal auth checks.
- [Use an AI Assistant to Create Payment Fraud Rules](https://www.chatprd.ai/how-i-ai/workflows/use-an-ai-assistant-to-create-payment-fraud-rules) — Runbook for having a coding assistant draft Stripe Radar rules (for example card country not matching IP country), then reviewing them in the dashboard, estimating impact on past payments and monitoring after activation, without giving the assistant payment data.

### Fable 5.2 review

- [Fable 5.2 Review: Creative Enough to Build a Typewriter, Still Bad at Web Design](https://www.chatprd.ai/how-i-ai/fable-5-2-review-creative-enough-to-build-a-typewriter-still-bad-at-web-design) — Hands-on first look: strong at creative and complex builds (a working 3D typewriter, animated brand characters, assembly steps from photos) but weak at unguided web design; Opus 5.5 stays the default for daily coding.
- [Animate Brand Characters for Marketing Videos with Fable 5.2](https://www.chatprd.ai/how-i-ai/workflows/animate-brand-characters-for-marketing-videos-with-fable-5-2) — Runbook: upload character images and a brand guide, prompt the model to produce walking, cheering and jumping sprites, check motion and brand fit, then use them in a video project.
- [Create Flat-Pack Furniture Assembly Instructions from Photos](https://www.chatprd.ai/how-i-ai/workflows/create-flat-pack-furniture-assembly-instructions-from-photos) — Runbook for turning photos of unlabelled furniture parts into a diagram and numbered assembly steps, with a warning to check each step against the real parts.
- [Build an Interactive 3D Application Using a Reference Project](https://www.chatprd.ai/how-i-ai/workflows/build-an-interactive-3d-application-using-a-reference-project) — Runbook for building an interactive 3D app from a good open-source reference project and a clear concept: get the core interaction (typing onto the virtual page) working and tested first, then add features one at a time.

## Packages and tools

- [Claude Code](https://www.claude.com/product/claude-code) — Anthropic's agentic coding tool, used here to maintain a household knowledge base of Markdown files. · area: ai-llm
- [Obsidian](https://obsidian.md/) — Markdown note app used to inspect and edit the files the agent maintains. · area: utilities
- [DAKboard](https://dakboard.com/) — Wall display service that shows the generated household dashboard page. · area: frontend-ui
- [GitHub](https://github.com/) — Used for the family's shared scripts, after Claude suggested it to avoid file conflicts. · area: devops-infra
- [Dropbox](https://www.dropbox.com/) — File sync used for the everyday household files instead of Git. · area: utilities
- [Vercel Firewall](https://vercel.com/docs/vercel-firewall) — Edge firewall used to block traffic from certain countries, which cut abuse sharply. · area: security
- [Vercel BotID](https://vercel.com/docs/botid) — Bot detection that classifies requests on expensive AI routes before the model call. · area: security
- [Stripe Radar](https://stripe.com/radar) — Stripe's fraud screening, with custom rules drafted by a coding assistant in the linked workflow. · area: security
- [Model Context Protocol](https://modelcontextprotocol.io/) — The connector protocol whose custom-server support a fraudster abused as an always-on compute worker. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used to help file cybercrime reports and draft fraud rules. · area: ai-llm
- [Claude](https://www.anthropic.com/claude) — Anthropic's model family; the review compares Fable 5.2 with Opus 5.5 and says Fable 5.2 is launching across the API, cloud platforms, apps and Claude Code. · area: ai-llm

## Worth learning next

- Per-user cost metering and rate limiting for LLM endpoints in a Node.js API.
- Abuse detection on AI routes (bot detection, anomaly thresholds, kill switches).
- Structuring CLAUDE.md and memory files so agent context stays small and accurate.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-fable-52-review-how-i-fight
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e51e94f3f196b)
