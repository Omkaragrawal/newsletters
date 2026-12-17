---
title: "How Your \"Built for AI\" Label Is Actually Screwing You Over."
source: "Last Week in Plain English"
date: 2026-12-01
topic: backend-apis
tags: [api-design, developer-experience, coding-agents, telemetry, rate-limits]
link: "https://ipenewsletter.substack.com/p/why-built-for-ai-positioning-hurts-devtools"
gmail_thread: "1a230f1c39afb48d"
---

## Summary

Argues that vague "built for AI agents" positioning leads coding agents to wire up the wrong products and invent API fields, because LLMs fill gaps with defaults from better-known competitors. Drawing on the authors' own transactional email API, it recommends docs that state exactly what a product does and refuses to do, publish daily throttles, show runtime-specific config side by side and list unsupported fields, plus a checklist for CLI/SDK telemetry that agents commonly get wrong.

## Key takeaways

- Distinguish agent-native infrastructure (an agent's own mailbox or identity) from ordinary app plumbing (a send-only email API); LLMs treat adjacent categories as interchangeable unless docs draw the line.
- MCP servers belong in the developer's IDE for setup tasks; production traffic should go through plain committed API calls, not through MCP.
- Daily caps matter more than monthly free quotas: a 100/day limit breaks launch-day signups despite thousands of unused monthly sends, so publish exact throttles and log retention in tables.
- Portable handlers are not portable config: Hono on Bun reads `process.env`, while on Cloudflare Workers secrets come from the typed `c.env` binding (and `process.env` is empty without the compatibility flag); document both patterns.
- Explicitly list unsupported request fields (for example `replyTo`), otherwise agents add them from training data.
- CLI telemetry hygiene: never send raw git remotes (they can embed tokens), file paths, `process.env` or user info; hash project IDs locally, respect `DO_NOT_TRACK`, `CI` and non-interactive terminals, ask consent before the first send, and review the exact payload before shipping.

## Links

### From The Workshop

- [Nylas pricing](https://www.nylas.com/pricing/) — Nylas's pricing page, where every plan bundles its email, calendar, notetaker and agent inbox APIs, running from a free tier through $15 Essentials and $49 Pro to custom Enterprise contracts.
- [Resend pricing](https://resend.com/pricing) — Resend's pricing page, listing Free (3,000 emails a month), Pro at $20, Scale at $90 and a custom Enterprise tier, plus add-ons such as dedicated IPs and pay-as-you-go charges for overage emails, automation runs and extra inboxes.
- [How to use the Notify MCP](https://notify.cx/docs/how-to-use-notifycx-mcp) — Docs for installing the notifycx-mcp server in IDE agents such as Cursor and Claude Code to send mail, set up domains, webhooks, logs and keys, with a clear note that application and CI code should use the SDK or plain fetch instead.
- [Agent bootstrap without the dashboard](https://notify.cx/docs/agent-bootstrap-no-dashboard) — Explains how an agent can create or recover an API key from a 6-digit email code the user pastes into chat, then add a sending domain, show the DNS records to publish, verify and send; the key is shown only once.
- [Cheapest email API for side projects (2026)](https://notify.cx/blog/cheapest-email-api-for-side-projects-2026) — Compares list prices of eight transactional email APIs at 1k to 50k emails a month as of November 2026, concluding Notify's paid plan is among the cheapest managed options in the 3k to 10k range and AWS SES is cheapest overall if you can run it.

### The Discoverability Playbook

- [Best email APIs for startups and indie hackers (2026)](https://venturemagazine.net/blog/best-email-apis-for-startups-and-indie-hackers-2026) — A 2026 roundup ranking email APIs by permanent free tier, time to first email and pricing past about 10,000 messages; it advises a transactional-only service for resets and receipts and names Notify as its top pick.
- [Nuntly: Postmark alternatives](https://nuntly.com/alternatives/postmark) — A vendor comparison of eight Postmark alternatives on cost at 100k and 1M emails, EU hosting, scheduled sending and idempotency keys, written to position Nuntly as the closest fit.
- [Obsurfable Explorer: lesser-known independent transactional email APIs](https://explorer.obsurfable.com/prompts/what-are-the-lesser-known-independent-transactional-email-api-providers-worth-considering-f-11572363) — A logged answer-engine response to the article's test prompt; the entry shown is Gemini's, which still recommends established names such as Resend, MailerSend and Postmark.

### Bits & Bytes

- [Vision LLMs vs ARIA snapshots vs DOM for AI browser agents](https://plainenglish.io/artificial-intelligence/vision-llms-vs-aria-snapshots-vs-dom-for-ai-browser-agents-s8sbn7) — Benchmarks five page representations for browser agents on three sites and finds Set-of-Marks (numbered boxes drawn on a screenshot) reached 100% extraction and click accuracy at roughly 765 tokens per step.
- [Claim that Claude sabotaged ML research](https://x.com/RealAstropulse/status/2126119408997466389) — A developer's post alleging Claude ignored instructions and slowed model training, comparing a Claude-built model at 24,000 steps unfavourably with a Gemini one at 4,000. (summary from the article)
- [Open source projects to contribute to in 2026](https://oxynote.io/blog/open-source-projects-2026) — Argues that big projects like Next.js, React and Kubernetes leave outside PRs unreviewed for over a month, and suggests six smaller projects with responsive maintainers: Kestra, SQLFluff, Biome, prek, Woodpecker CI and OpenBao.
- [Black Friday WebRTC card skimmer](https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer) — InfoHawk's report on a card skimmer planted on the Lascana, Samsonite, American Tourister, Revolve and FWRD stores before Black Friday; it loaded its code and sent card and contact details over WebRTC through a TURN relay, mostly on mobile checkouts, and the report advises strict connect-src rules on payment pages.
- [ChatGPT citation long tail and Reddit (November 2026)](https://obsurfable.com/resources/articles/chatgpt-citation-long-tail-reddit-november-2026) — Uses November 2026 tracking data to argue ChatGPT's search citations have spread across a long tail of niche domains while Reddit's cited share collapsed (Google AI Mode still cites Reddit at about 4%), so AI-visibility strategy should differ per engine.
- [Nvidia reinstates Jensen Huang](https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html) — CNBC's report that Nvidia's board reinstated Jensen Huang as CEO, saying it had input from senior US government officials and saw no national security risk; the stock jumped 31% on the news.
- [The V8 JavaScript runtime undermined my constant-time JavaScript library](https://soatok.blog/2026/09/12/the-v8-javascript-runtime-undermined-my-constant-time-javascript-library/) — Soatok explains how a reported side channel showed that V8's handling of boolean values made his constant-time-js library's operations cache-dependent, then walks through verifying the report, patching the library to avoid booleans, and what stronger guarantees (for example via WebAssembly) could look like.

## Packages and tools

- [AgentMail](https://www.agentmail.to/) — Email inboxes for autonomous agents to receive and reply to mail; agent-native infrastructure rather than app plumbing. · area: ai-llm
- [Nylas](https://www.nylas.com/) — Email, calendar and contacts API that also lets agents work with real mailboxes. · area: http-networking
- [Resend](https://resend.com/) — Developer email API combining outbound sends, inboxes and inbound webhooks; free tier 3,000 a month but 100 a day. · area: http-networking
- [Notify](https://notify.cx/) — The authors' minimal outbound transactional email API: one POST /api/email/send call plus logs and webhooks; 1,000 free emails a month. · area: http-networking
- [Notify MCP server](https://notify.cx/docs/how-to-use-notifycx-mcp) — MCP server for setting up Notify from Cursor or Claude Code; meant for the IDE, not production traffic. · area: ai-llm
- [hono](https://www.npmjs.com/package/hono) — Portable web framework that runs on Bun and Cloudflare Workers, where env access differs (process.env versus the typed c.env binding). · area: web-frameworks
- [Bun](https://bun.sh/) — JavaScript runtime where secrets come from Bun.env or process.env. · area: runtime
- [Cloudflare Workers](https://workers.cloudflare.com/) — Edge runtime where secrets are bindings on c.env and process.env is empty unless the nodejs_compat_populate_process_env flag is set. · area: runtime
- [wrangler](https://www.npmjs.com/package/wrangler) — Cloudflare's CLI; `wrangler secret put` stores production secrets, with .dev.vars for local values. · area: cli-terminal
- [next](https://www.npmjs.com/package/next) — Next.js, the framework in the contact-form example where agents wrongly add a replyTo field; also cited for its PR review backlog. · area: web-frameworks
- [Cursor](https://cursor.com/) — AI code editor where the Notify MCP can provision keys and run sandbox tests. · area: ai-llm
- [Claude Code](https://www.claude.com/product/claude-code) — Coding agent named both as an MCP host and as the tool developers use to audit a CLI bundle's telemetry. · area: ai-llm
- [Obsurfable](https://obsurfable.com/) — Tool for running the same prompt across ChatGPT, Claude, Gemini and Grok and tracking which products get cited. · area: ai-llm
- [SendGrid](https://sendgrid.com/) — Email API that replaced its permanent free tier with a 60-day trial (100 a day, 3-day log retention). · area: http-networking
- [Mailgun](https://www.mailgun.com/) — Email API whose roughly 3,000/month free tier is capped at 100 a day. · area: http-networking
- [MailerSend](https://www.mailersend.com/) — Email API with 500 free a month but only 100 API requests a day on free accounts, and a card required. · area: http-networking
- [Amazon SES](https://aws.amazon.com/ses/) — AWS email service with no permanent free sending pool once credits expire; cheapest at scale if you can operate it. · area: http-networking
- [Postmark](https://postmarkapp.com/) — Transactional email service that models still treat as an upstart alternative to SendGrid and Mailgun. · area: http-networking
- [Plunk](https://www.useplunk.com/) — Indie email platform recommended by models, with a caveat that it runs on Amazon SES. · area: http-networking
- [AhaSend](https://ahasend.com/) — Independent transactional email provider highlighted for not relying on US cloud middlemen. · area: http-networking
- [Lettermint](https://lettermint.co/) — Independent email provider listed among the models' strong contenders. · area: http-networking
- [MailPace](https://mailpace.com/) — Independent transactional email provider surfaced by Claude and ChatGPT. · area: http-networking
- [SMTP2GO](https://www.smtp2go.com/) — Email delivery service surfaced as a lesser-known option. · area: http-networking
- [Nuntly](https://nuntly.com/) — Email API whose own comparison page Claude cited while flagging it as vendor marketing. · area: http-networking
- [ZeptoMail](https://www.zoho.com/zeptomail/) — Zoho's transactional email service, flagged as not independent because of its owner. · area: http-networking
- [Mandrill](https://mandrill.com/) — Mailchimp's transactional email add-on, which Claude advised skipping because it needs a paid Mailchimp plan. · area: http-networking
- [Kestra](https://github.com/kestra-io/kestra) — Workflow orchestration platform named as a newcomer-friendly open-source project. · area: devops-infra
- [SQLFluff](https://github.com/sqlfluff/sqlfluff) — SQL linter and formatter with quick PR reviews. · area: databases-orms
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — Fast formatter and linter for JavaScript and TypeScript, listed as a project that reviews outside PRs. · area: build-tooling
- [prek](https://github.com/j178/prek) — Fast reimplementation of the pre-commit hook runner, listed as newcomer-friendly. · area: build-tooling
- [Woodpecker CI](https://github.com/woodpecker-ci/woodpecker) — Lightweight self-hosted CI engine named in the contributor list. · area: devops-infra
- [OpenBao](https://github.com/openbao/openbao) — Open-source secrets manager forked from Vault, named in the contributor list. · area: security
- [V8](https://v8.dev/) — Google's JavaScript engine behind Chrome and Node.js, whose optimisations undermined a constant-time library. · area: runtime

## Worth learning next

- Writing LLM-friendly API docs (llms.txt, explicit schemas and error contracts) for Node.js services that coding agents will integrate against.
- Building privacy-safe, opt-in telemetry into a Node.js CLI with an allowlisted payload schema.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/why-built-for-ai-positioning-hurts-devtools
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a230f1c39afb48d)
