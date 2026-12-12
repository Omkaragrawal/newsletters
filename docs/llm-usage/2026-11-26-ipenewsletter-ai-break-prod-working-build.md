---
title: "Your AI Will Happily Break Prod Just to Get a Working Build."
source: "Last Week in Plain English"
date: 2026-11-26
topic: llm-usage
tags: [coding-agents, agents-md, serverless, secrets-management]
link: "https://ipenewsletter.substack.com/p/why-your-ai-will-happily-break-prod-just-to-get-a-working-build"
gmail_thread: "1a216e956c0cf454"
---

## Summary

The issue argues that coding agents take the shortest path to a working local build and paste docs verbatim, so runtime traps that humans used to catch now reach production. It shares lessons from rewriting docs for serverless hosts and app builders, a checklist for agent rule files (AGENTS.md, CLAUDE.md, Cursor rules), and a short news roundup including PostgreSQL 19 features.

## Key takeaways

- On serverless hosts like Vercel, the process freezes once the response is sent, so fire-and-forget background work (e.g. sending a password-reset email after responding) silently dies; test examples on the actual target host.
- App builders handle server secrets differently, and VITE_* or NEXT_PUBLIC_* variables end up in the browser; agents often call APIs from the client and leak keys.
- Split agent prompts: one for secret config and a server helper, a second for wiring it into the feature, to avoid mixed client/server code.
- Rule files: scope Cursor rules with globs instead of alwaysApply; keep shared conventions in AGENTS.md (read by Codex, Cursor and most CLIs) to avoid out-of-sync files.
- Add explicit "never do X" guardrails (no secrets in public env vars, no hand-edited migrations, no `any`), explicitly ban outdated syntax after upgrades, and inline a 10-line canonical example rather than linking docs.
- News: PostgreSQL 19 adds REPACK CONCURRENTLY, faster bulk inserts and INSERT ... ON CONFLICT DO SELECT for get-or-create.

## Links

### From the workshop

- [Lovable](https://lovable.dev) — Lovable's home page, pitching an AI builder that turns plain-language prompts into full-stack apps and websites and handles hosting, backend infrastructure and security scans.
- [Bolt](https://bolt.new) — Bolt's home page, describing a chat-based AI builder for websites, apps and prototypes that comes with hosting, databases, authentication and custom domains built in.
- [v0](https://v0.app) — The landing page for v0, Vercel's AI tool for building full-stack web apps from a prompt, with templates, GitHub sync, a visual design mode and one-click deployment to Vercel.
- [Auth.js](https://authjs.dev) — The home page of Auth.js, the open-source authentication library for web frameworks such as Next.js, SvelteKit and Express, with short setup examples and links to guides; it notes the project has joined Better Auth.
- [SvelteKit](https://svelte.dev/docs/kit) — The introduction to SvelteKit's docs, explaining what the framework adds on top of Svelte (routing, rendering modes, image optimisation) and how it compares with Next and Nuxt.
- [Auth.js Nodemailer provider](https://authjs.dev/getting-started/providers/nodemailer) — Auth.js docs for the Nodemailer provider, which signs users in with emailed magic links over SMTP; covers setup, the required database adapter, and customising the email, token and address handling.

### The agent-ready checklist

- [Cursor rules](https://cursor.com/docs/context/rules) — Cursor's docs on project rule files, including scoping a rule to file paths with globs instead of applying it on every turn. (not read: failed)

### Bits and bytes

- [Microsoft says months-old bug caused global Microsoft 365 outage](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-months-old-bug-caused-global-microsoft-365-outage/) — BleepingComputer on the nearly day-long global Microsoft 365 outage on November 12, traced to a July bug in gateway servers that weaker test hardware missed and that a traffic surge turned into a worldwide cascade.
- [Influence of retrieval fan-out and Google SERPs in ChatGPT (AirOps)](https://www.airops.com/research/influence-of-retrieval-fanout-and-google-serps-in-chatgpt) — AirOps research on over 500,000 pages ChatGPT retrieved, showing that most are never cited, that top Google rankings still help, and that nearly a third of cited top-20 pages came only through ChatGPT's follow-up searches.
- [AI agents can pay for AWS Marketplace x402 products with Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/enable-ai-agents-to-pay-for-aws-marketplace-x402-products-with-amazon-bedrock-agentcore-payments/) — AWS's post on Bedrock AgentCore payments now supporting AWS Marketplace, so agents can pay per request for x402-enabled APIs and data billed to your AWS account, with budgets and audit trails, plus a sample research agent.
- [PostgreSQL 19 release notes](https://www.postgresql.org/docs/19/release-19.html) — The official PostgreSQL 19 release notes, covering new features such as REPACK CONCURRENTLY, plan-advice extensions, read-your-writes waits on standbys and sequence replication, plus performance gains and the breaking changes to check before upgrading.
- [CMU opens access to top computer science classes through free CS Learn platform](https://www.cmu.edu/cbd/news/2026/cmu-opens-access-to-top-computer-science-classes-through-free-cs-learn-platform.html) — Carnegie Mellon's announcement of CS Learn, which puts recordings of selected CS courses, from generative AI to software architecture, online for free, and how a student-built AI system edits the recordings to protect student privacy.
- [CS Learn (Carnegie Mellon)](https://www.cs.cmu.edu/learn/) — Carnegie Mellon's CS Learn page, listing the free CS lectures now on YouTube and upcoming courses, and outlining plans for self-paced courseware with instant feedback and later AI tutoring.

## Packages and tools

- [Auth.js](https://www.npmjs.com/package/next-auth) — Auth library (published as next-auth for Next.js); v5 magic links can skip SMTP by overriding sendVerificationRequest · area: security
- [SvelteKit](https://www.npmjs.com/package/@sveltejs/kit) — Svelte's app framework; version 3 changes how private environment variables are imported · area: web-frameworks
- [nodemailer](https://www.npmjs.com/package/nodemailer) — SMTP email library behind Auth.js's default email provider, awkward on edge and serverless hosts · area: http-networking
- [Playwright](https://www.npmjs.com/package/playwright) — Browser automation library; a featured guide explains Docker memory blowups from per-page contexts and zombie Chromium processes · area: testing
- [Puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome library with the same Docker memory pitfalls · area: testing
- [Docker](https://www.docker.com) — Container runtime where the browser automation memory issues show up · area: devops-infra
- [Next.js](https://nextjs.org) — React framework; agents still default to the Pages Router and to NEXT_PUBLIC_ variables that expose secrets · area: web-frameworks
- [Tailwind CSS](https://tailwindcss.com) — CSS framework; agents often write v3 syntax when the project uses v4 · area: frontend-ui
- [Vercel](https://vercel.com) — Serverless host that freezes functions once a response is sent, killing fire-and-forget email sends · area: devops-infra
- [Cloudflare Workers](https://workers.cloudflare.com) — Edge runtime named as a common deploy target for agent-written code · area: devops-infra
- [Supabase Edge Functions](https://supabase.com/docs/guides/functions) — Server functions where Lovable apps must keep API keys · area: devops-infra
- [Lovable](https://lovable.dev) — AI app builder that hides server secrets in its own panel · area: ai-llm
- [Bolt](https://bolt.new) — AI app builder with its own secrets panel · area: ai-llm
- [v0](https://v0.app) — Vercel's AI app builder · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor that reads .cursor/rules and also AGENTS.md · area: ai-llm
- [Claude Code](https://code.claude.com) — Anthropic's coding agent, which reads CLAUDE.md · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, which merges AGENTS.md files from the repo root down · area: ai-llm
- [SendGrid](https://www.npmjs.com/package/@sendgrid/mail) — Twilio's email API; its nested personalizations payload was contrasted with a flat JSON body · area: http-networking
- [PostgreSQL 19](https://www.postgresql.org/docs/19/release-19.html) — New release with REPACK CONCURRENTLY, faster bulk inserts and INSERT ... ON CONFLICT DO SELECT · area: databases-orms
- [x402](https://www.x402.org) — HTTP payment protocol that AWS Marketplace now accepts from AI agents · area: http-networking

## Worth learning next

- Writing an AGENTS.md for a Node.js backend repo with build/test commands and never-do rules.
- Background work on serverless (waitUntil, queues) versus long-running Node.js servers.
- PostgreSQL 19 ON CONFLICT DO SELECT for idempotent get-or-create.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/why-your-ai-will-happily-break-prod-just-to-get-a-working-build
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a216e956c0cf454)
