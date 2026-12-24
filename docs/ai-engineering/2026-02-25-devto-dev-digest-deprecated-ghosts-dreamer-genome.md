---
title: "The deprecated ghosts haunting AI, a \"dreamer genome\" for agents, community wins & more! | DEV Digest"
source: "DEV Community Digest"
date: 2026-02-25
topic: ai-engineering
tags: [dev-digest, ai-agents, agent-memory, ai-coding, amazon-bedrock, code-review]
link: ""
gmail_thread: "19c92027343256f9"
---

## Summary

DEV's weekly community newsletter, with its Top 7 posts of the week. The AI-heavy picks cover why coding models keep producing outdated patterns, an autonomous-agent memory design that turns criticism into rules, the case for reviewing AI output rather than only generating it, and a production hardening story for an AI agent on Amazon Bedrock AgentCore. It also announces a new DEV Education Track on multi-agent systems with Google's ADK and a weekend build challenge.

## Key takeaways

- Coding models carry "statistical momentum" from old training data: they kept generating MCP servers over SSE long after Streamable HTTP replaced it, so encode current standards in tooling, templates and linters, not just in prompts.
- Keep agent instruction files (AGENTS.md and the like) modular and prune them regularly; test whether a rule is still needed by checking if the model gets it right with no prompt at all.
- Putting an agent behind a browser with only Cognito auth leaves nowhere for rate limiting or validation: front it with API Gateway + WAF, put a Lambda between the gateway and the agent, and switch the agent to IAM auth to close the bypass.
- Serve conversation history from its own endpoint (Lambda + DynamoDB/agent memory) so reading history never invokes the LLM.
- Code generation got cheap but verification didn't; at 5x output a 100k-line codebase can balloon by orders of magnitude, so automated review on every commit, with humans judging flagged anomalies, becomes the bottleneck skill.
- An agent memory with priority-tiered observations, self-imposed rules and a separate "consolidator" that checks claims against git history is one way to make feedback ("80% of your findings were false positives") change future behaviour; whether it works is still unproven.

## Links

- [Who Are We Still Writing Technical Articles For?](https://dev.to/pascal_cescato_692b7a8a20/who-are-we-still-writing-technical-articles-for-i64) — Argues the audience for technical articles is now smaller and more attentive, since docs, instant answers and AI tutorials cover step-by-step help; the posts that last record real decisions, trade-offs and failures.
- [What Happens When You Tell an Autonomous Agent It's Wrong](https://dev.to/rsdouglas/what-happens-when-you-tell-an-autonomous-agent-its-wrong-1k5g) — Describes the "dreamer" blueprint in OpenSeed, where Docker-hosted agents keep tiered observations, self-made rules, a mutable purpose file and "dreams" written by a consolidator that verifies claims with bash and git. A security agent told most of its findings were false positives logged a permanent memory, added a verification checklist and rewrote its purpose; the long-term effect is not yet measured.
- [The Ghost in the Training Set](https://dev.to/abahgat/the-ghost-in-the-training-set-496n) — Shows models falling back on superseded patterns (MCP over SSE instead of Streamable HTTP) and recommends enforcing standards in tooling, modular and regularly pruned instruction files, a "zero-prompt test", and treating agent configs like shared editor configs.
- [The Future Belongs to Those Who Can Refute AI, Not Just Generate With AI](https://dev.to/shrsv/the-future-belongs-to-those-who-can-refute-ai-not-just-generate-with-ai-28i0) — Uses Popper's idea of knowledge surviving refutation to argue AI output is provisional; warns that sustained 5x output would explode codebase size and proposes AI reviewers that flag anomalies for humans on every commit, which the author is building as git-lrc.
- [Migrating from Jekyll to Hugo… or not](https://dev.to/nfrankel/migrating-from-jekyll-to-hugo-or-not-57k4) — A blogger weighs leaving Jekyll (gems broken on Ruby 4, slowing project) for faster Hugo, but stops because Jekyll generators have no Hugo equivalent and Hugo's external Asciidoctor rendering pushed CI builds from about 2 to over 10 minutes.
- [From POC to Production Ready: What Changed in My AI Agent Architecture](https://dev.to/morganwilliscloud/from-poc-to-production-ready-what-changed-in-my-ai-agent-architecture-3dk7) — Walks through hardening an agent on Bedrock AgentCore Runtime: adding API Gateway and WAF, fixing an auth bypass with a Lambda in front and IAM auth on the agent, and a separate Lambda/DynamoDB/AgentCore Memory endpoint for conversation history.
- [How a Dev Friend and I Brought Two Avatars to Life](https://dev.to/itsugo/how-a-dev-friend-and-i-brought-two-avatars-to-life-chp) — Two developers in India and Japan make two animated avatars talk, modelling dialogue as structured data and advancing when an animation ends or a timeout fires.
- [Introducing our next DEV Education Track: Build Multi-Agent Systems with ADK](https://dev.to/devteam/introducing-our-next-dev-education-track-build-multi-agent-systems-with-adk-4bg8) — An intermediate self-paced track on building collaborating specialist agents with Google's Agent Development Kit, the A2A protocol and Cloud Run.
- [Build Apps with Google AI Studio](https://dev.to/deved/build-apps-with-google-ai-studio) — DEV's first, easier education track, on building apps with Google AI Studio. (not read: failed)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-2phc) — The web version of this week's Top 7 list. (not read: failed)

## Packages and tools

- [OpenSeed](https://github.com/openseed-dev/openseed) — Open-source platform for running autonomous AI agents ("creatures") in Docker containers with layered memory. · area: ai-llm
- [git-lrc](https://github.com/HexmosTech/git-lrc) — AI code reviewer that hooks into git commit to review diffs before they land. · area: ai-llm
- [Hugo](https://github.com/gohugoio/hugo) — Fast static site generator written in Go. · area: build-tooling
- [Jekyll](https://github.com/jekyll/jekyll) — Ruby static site generator; its gems clash with Ruby 4. · area: build-tooling
- [Asciidoctor](https://github.com/asciidoctor/asciidoctor) — AsciiDoc processor; slow when Hugo calls it externally. · area: build-tooling
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) — AWS runtime and memory service for hosting AI agents. · area: ai-llm
- [Google Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's framework for building multi-agent systems. · area: ai-llm
- [VRoid Studio](https://vroid.com/en/studio) — Tool for creating 3D avatars used in the avatar project. · area: frontend-ui

## Worth learning next

- Hardening an LLM endpoint on AWS: API Gateway + WAF rate limits, Lambda authorisers and IAM auth between services.
- Keeping coding agents current: lint rules and templates that enforce new APIs (e.g. MCP Streamable HTTP) instead of prompt reminders.
- Agent memory design: separating raw observations, rules and consolidated summaries.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c92027343256f9)
