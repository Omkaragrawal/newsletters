---
title: "DEV Community: Can AI agents maintain our software architecture documentation? | DEV Digest"
source: "DEV Community"
date: 2026-11-30
topic: llm-usage
tags: [coding-agents, architecture-docs, agent-observability, oracle-cloud, data-engineering, digest]
link: ""
gmail_thread: "1a22cdfd39b949c4"
---

## Summary
This DEV Community digest opens with a workflow for keeping architecture documentation current with an AI agent, using Obsidian notes and Claude with a human approving changes. Other useful items explain why loop detection misses most wasted agent tokens, how to tell apart the three causes of Oracle Cloud's NotAuthorizedOrNotFound error, and how a basketball stats hobby grew into a data platform. The rest are project and community posts.

## Key takeaways
- An agent can check architecture decision records and domain maps against the actual code and propose weekly updates, while a human keeps the final say.
- Detecting repeated tool calls catches loops but misses fixation and habitual double-checking, which waste far more tokens and can repeat a wrong answer.
- Oracle Cloud returns one error for "not found" and "not allowed"; check the CLI profile, the IAM policies and the resource OCID and region in turn.
- A side project becomes a real data system once you handle incomplete data, reliable ingestion and a maintainable layout.
- Terminal tools can go further than expected, even basic 3D editing.

## Links

- [Can AI agents maintain our software architecture documentation?](https://dev.to/damcosset/can-ai-agents-maintain-our-software-architecture-documentation-2jli) — Describes a workflow that pairs Obsidian with Claude to organise Markdown docs, keep domain maps, check architecture decisions against the codebase and draft weekly maintenance proposals for human review. (summary from the issue)
- [New Mask. Same Mission. Akhouri Systems, Reborn.](https://dev.to/akhouri-systems/new-mask-same-mission-akhouri-systems-reborn-mch) — A rebrand post for a set of small offline-first utilities that need no account and send no telemetry. (summary from the issue)
- [The Check That Catches the Loop Misses the Fixation](https://dev.to/aheadkit/the-check-that-catches-the-loop-misses-the-fixation-56hg) — Shows that trace checks for duplicate tool calls stop obvious agent loops but miss fixation and routine re-checking, which account for most token waste and can hide repeated wrong output. (summary from the issue)
- [Building Red Observatory: From Basketball Statistics to a Data Platform](https://dev.to/ptzivras/building-red-observatory-from-basketball-statistics-to-a-data-platform-1p5e) — How a personal basketball stats tracker became a data engineering project with ingestion pipelines, handling of gaps in the data and a maintainable design. (summary from the issue)
- [3Draft: Terminal based 3D editor](https://dev.to/startupcafe/3draft-terminal-based-3d-editor-4koa) — A command-line 3D model editor built on a modern runtime and web graphics standards, with install steps and examples to try. (summary from the issue)
- [NotAuthorizedOrNotFound on OCI: three causes and three commands to tell them apart](https://dev.to/gonzalogjuka/notauthorizedornotfound-on-oci-authorization-failed-or-requested-resource-not-found-has-three-5ce8) — Explains how to split Oracle Cloud's ambiguous error by checking the active CLI profile, the IAM policies that apply and the resource identifiers and region. (summary from the issue)

## Packages and tools

- [Obsidian](https://obsidian.md) — Markdown knowledge base used to hold the architecture docs the agent maintains · area: utilities
- [OCI CLI](https://github.com/oracle/oci-cli) — Oracle Cloud command-line tool used to diagnose the authorization error · area: cli-terminal

## Worth learning next
- Track agent traces for patterns beyond exact repeats, such as re-reading the same file or re-running the same check.
- Keep architecture decision records next to the code so an agent can compare them with reality.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22cdfd39b949c4)
