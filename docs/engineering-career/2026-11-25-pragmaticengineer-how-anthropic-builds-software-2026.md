---
title: "How Anthropic builds software in 2026 with Katelyn Lesse"
source: "The Pragmatic Engineer"
date: 2026-11-25
topic: engineering-career
tags: [ai-coding, code-review, oncall, migration, rust]
link: "https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in"
gmail_thread: "1a213c84522fbb80"
---

## Summary

Podcast notes with Anthropic's head of platform engineering covering the five-month rewrite of the Claude Messages API from a Python monolith to Rust and how agentic workflows have changed engineering there. The 12 takeaways span verification by shadow traffic, an always-on review classifier, AI-first oncall triage, team structure, interviews and promotions.

## Key takeaways

- The API (auth, tokenisation, billing, safety checks before calling the GPU stack) was rewritten from Python to Rust in about five months by engineers who were not Rust experts, driven by CPU footprint and CPU scarcity.
- Verification replaced line-by-line review: the Rust service shadowed the Python API until responses matched, and engineers closely read only about 20% of generated code. The lesson is to make work verifiable rather than review everything.
- A review classifier runs on every PR: decides whether human review is needed (mechanical changes like SDK bumps can skip it), how many reviewers based on risk, and which teams to route to.
- A Claude agent shadowed the oncall rotation for months and now triages alerts first (real versus noise) before paging humans; it does not yet handle incidents alone.
- Unchanged: planning and cross-team alignment take as long as before (engineers spend more time coordinating than implementing), and two-pizza teams of 5-8 still own systems and oncall.
- Anthropic's own write-up of the rewrite reports about 70% less CPU per request and roughly 20% lower median time to first token, shipped with no downtime.
- Coding interviews were phased out after strong candidates failed them; promotions now judge impact (CPU saved, latency cut, incidents avoided) rather than time to complete projects.

## Links

- [How Anthropic builds software in 2026 (YouTube episode)](https://www.youtube.com/watch?v=9oNvKMd7xJo) — The full video of the conversation with Katelyn Lesse, with chapters on the Rust rewrite, shadow-traffic verification, Managed Agents, oncall with Claude, interviews and promotions. (summary from the article)
- [Migrating the Claude API to Rust](https://www.anthropic.com/research/migrating-api-to-rust) — Anthropic's own write-up of the rewrite: the old Python API served as the correctness oracle, live traffic was shadowed and compared step by step, and teams of Claude agents diagnosed and fixed mismatches in nested loops. It reports roughly 70% less CPU per request and about 20% lower median time to first token, with no downtime.
- [The new set of problems for engineers to solve](https://www.katelynlesse.com/blog/new-problems-for-engineers-to-solve) — Katelyn argues that multi-agent systems need engineers to solve fresh problems in infrastructure, agent identity and authorisation, isolation and security, and monitoring that can stop runaway agents, and frames this as good news for engineers worried about their skills.
- [Project Hail Mary by Andy Weir](https://www.penguinrandomhouse.com/books/611060/project-hail-mary-by-andy-weir/) — Penguin Random House's page for Andy Weir's novel about a lone astronaut who wakes with amnesia on a last-chance mission to save Earth, here in a movie tie-in edition.
- [Ruby on Rails Tutorial by Michael Hartl](https://www.railstutorial.org/) — The sign-up page for the paid Ruby on Rails Tutorial course from Learn Enough, which teaches building and deploying web apps with Rails 8 through an ebook, screencasts and exercises.
- [Scaling Managed Agents with stable interfaces](https://www.anthropic.com/research/managed-agents) — Describes how Anthropic's hosted service for long-running agents is split behind stable interfaces for the session log, the harness and the sandbox, so each part can be replaced alone; separating the reasoning loop from execution made failures recoverable and kept credentials away from generated code.
- [Claude is a space to think](https://www.anthropic.com/news/claude-is-a-space-to-think) — Anthropic's announcement that Claude will stay free of ads, because ad incentives could bias answers and reward engagement over helpfulness; revenue is to come from subscriptions and enterprise deals.
- [What the CPU shortage means for software teams](https://www.katelynlesse.com/blog/cpu-shortage-software-teams) — Argues that AI agents and datacenter build-outs have caused a CPU shortage, with server lead times near six months and prices up 10-20%, and advises teams to forecast and reserve capacity early and fix poorly utilised fleets.
- [Hunger beats tenure: Advice for junior engineers](https://felixrieseberg.com/hunger-beats-tenure-advice-for-junior-engineers/) — An Anthropic engineering manager explains why he dropped classic coding interviews now that models beat humans at them, and tells juniors to tie their work to business goals and quickly prototype bold ideas.
- [Thariq's post on how engineers feel about their skills](https://x.com/trq212/status/2115544056038350960) — A post on X about technical people feeling their hard-won skills are becoming useless, cited in the identity-crisis part of the episode. (summary from the article)
- [Claude Messages API reference](https://platform.claude.com/docs/en/api/http/messages) — Reference for the endpoint the rewrite covers: creating a message from a list of input messages and counting tokens, with the full request and response schemas for content blocks, tools, caching, thinking and errors.
- [Stripe Accounts v2](https://docs.stripe.com/connect/accounts-v2) — Stripe Connect documentation for the v2 Account object, which uses role-based configurations (merchant, customer, recipient) so one account identity can take payments, be charged and receive transfers.
- [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview) — Docs for Anthropic's beta pre-built agent harness that runs Claude autonomously in managed or self-hosted infrastructure, aimed at long-running, stateful work without building your own loop or sandbox.
- [What is Claude Tag?](https://support.claude.com/en/articles/15594475-what-is-claude-tag) — Help article on the Slack integration that replaced the earlier Claude in Slack: users tag Claude in channels or DMs to do work with the organisation's tools, and it keeps memory per channel.
- [Claude prompt-cache diagnostics](https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics) — Docs for an opt-in Messages API feature that compares a request with an earlier one and reports why the prompt cache missed, such as a changed model, system prompt, tools or messages.
- [Redesigning source control at Anthropic (Scion)](https://www.anthropic.com/research/redesigning-source-control) — Explains why the volume of merges made git a bottleneck and how Anthropic built Scion, a version control system designed for always-on agents, and moved its monorepo to it in five months with Claude writing much of the code.

## Packages and tools

- [Rust](https://www.rust-lang.org/) — Systems language the Claude Messages API was rewritten in to cut CPU use. · area: runtime
- [Python](https://www.python.org/) — Language of the original API monolith that the Rust service shadowed. · area: runtime
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's agentic coding tool, used for most implementation work and for onboarding new hires. · area: ai-llm
- [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) — Hosted agent harness with session log, harness and sandbox behind stable interfaces; built by Katelyn's platform team. · area: ai-llm
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) — Open protocol for connecting models to external tools and data. · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, mentioned as also being used for onboarding at OpenAI. · area: ai-llm
- [Scion](https://www.anthropic.com/research/redesigning-source-control) — Anthropic's in-house version control system built for agents, replacing git for its monorepo. · area: devops-infra

## Worth learning next

- Shadow traffic as a verification harness for rewrites of a Node.js service.
- Risk-based PR routing and AI-assisted alert triage for a small backend team.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/how-anthropic-builds-software-in
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a213c84522fbb80)
