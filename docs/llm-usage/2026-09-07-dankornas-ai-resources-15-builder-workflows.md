---
title: "AI Resources of the Week #15: AI builder workflows, agents, and developer tools"
source: "Dan's AI Notes"
date: 2026-09-07
topic: llm-usage
tags: [coding-agents, kubernetes, knowledge-management, developer-tools, digest]
link: "https://dankornas.substack.com/p/ai-resources-of-the-week-15-ai-builder"
gmail_thread: "1a07b9038a087ec9"
---

## Summary

A short curated list of five open-source repos and one book for people building with AI: a tool for running a local process inside a live Kubernetes pod's context, a long-document LLM translator, an Obsidian AI assistant, a governance-as-code CLI for agent-driven delivery, and a skill for keeping an LLM-maintained Markdown wiki. Each item gets a one-paragraph pitch; there is no deeper analysis.

## Key takeaways

- mirrord lets you (or a coding agent) run a local process with a chosen pod's traffic, files and environment variables, so you can test changes against real cluster services without deploying.
- govctl treats "done" for AI-written code as phase-gated work: RFCs, ADRs, work items and verification guards live in the repo so agent patches stay reviewable and traceable.
- The LLM wiki skill keeps raw source evidence separate from maintained wiki pages and runs ingest, query and lint cycles, a pattern that fits a newsletter knowledge base like this one.
- Long-document LLM translation works by chunking, carrying context between segments and checkpointing the job.

## Links

- [Dan's AI Notes: AI Resources of the Week #15](https://dankornas.substack.com/p/ai-resources-of-the-week-15-ai-builder) — The issue itself; the book pick, Effective Platform Engineering, is only linked through a tracking redirect (not read: from issue text).

## Packages and tools

- [mirrord](https://github.com/metalbear-co/mirrord) — Runs a local process with the network, files and env of a live Kubernetes pod for debugging without a deploy · area: devops-infra
- [TranslateBooksWithLLMs](https://github.com/hydropix/TranslateBooksWithLLMs) — Desktop app that translates EPUB, SRT, DOCX and TXT with local or cloud LLMs, chunking and checkpointing long jobs · area: ai-llm
- [obsidian-Smart2Brain](https://github.com/your-papa/obsidian-Smart2Brain) — Free Obsidian plugin to chat with your notes through an AI assistant · area: ai-llm
- [govctl](https://github.com/govctl-org/govctl) — Governance-as-code CLI keeping RFCs, ADRs, work items and verification guards in the repo for AI-assisted delivery · area: cli-terminal
- [Karpathy-llm-wiki-bootstrap-skill](https://github.com/nanzhipro/Karpathy-llm-wiki-bootstrap-skill) — Installable agent skill for persistent LLM-maintained Markdown wikis with ingest, query and lint cycles · area: ai-llm

## Worth learning next

- Try mirrord against a staging Kubernetes service to debug a Node.js app locally.
- Keeping design decisions (ADRs) in the repo so coding agents follow them.

## Source

- Issue on the web: https://dankornas.substack.com/p/ai-resources-of-the-week-15-ai-builder
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07b9038a087ec9)
