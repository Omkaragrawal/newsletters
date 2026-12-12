---
title: "CODE Magazine: CODE Connections Issue 27: New issue, new editor"
source: "CODE Magazine"
date: 2026-11-03
topic: llm-usage
tags: [coding-agents, legacy-code, git, grounding, semantic-layer]
link: ""
gmail_thread: "1a19edec8b04cb95"
---

## Summary
This CODE Connections newsletter announces the November/December 2026 issue of CODE Magazine and introduces its new editor in chief, who plans a regular tips section and more coverage of building with AI. Its two blog posts are the useful part: pointing GitHub Copilot agents at any codebase by mounting it as a Git submodule in a separate host repo, and how Fabric IQ uses an ontology of entities, relationships and rules so AI agents answer business questions correctly. The rest of the mail promotes webinars, a training class and a Visual Studio subscriber offer.

## Key takeaways
- Keep AI investigation tooling (prompts, agent instructions, review rules) in one host repo and mount the code under study as a Git submodule; the target stays untouched and analysis is pinned to one commit.
- The same host repo lets you apply one set of review rules to any codebase you mount.
- AI agents get business questions wrong mainly because they do not know what your tables mean; a semantic layer or ontology fixes that.
- A well-documented Power BI semantic model is the best starting point for Fabric IQ grounding.
- The new editor invites article proposals from developers, even rough ones.

## Links

- [Hello, World](https://codemag.com/Article/2612011/Hello-World) — The new editor in chief, a CODE Consulting engineer since 2014, shares plans for the magazine, including a tips section in every issue and more on building with AI. (summary from the issue)
- [CODE Magazine November/December 2026 issue](https://codemag.com/Magazine/Issue/NovDev26) — The full issue, with articles on distilling models, team-level AI coding guidelines, part two of fine-tuning LLMs and reducing context switching. (summary from the issue)

### CODE Blogs

- [Software Archaeologist: Pointing GitHub Copilot Agents at Any Codebase with Git Submodules](https://www.codemag.com/Blog/AIPractitioner/point-github-agents-any-codebase) — John Miller keeps AI investigation tooling in a host repo and mounts the target code as a Git submodule, leaving it untouched, pinned to a commit and reviewed under one set of rules. (summary from the issue)
- [Fabric Intelligence: How Fabric IQ Grounds AI Answers in Your Business Data](https://www.codemag.com/Blog/fabric-intelligence/Fabric-iq-grounds-answers-biz-data) — Ginger Grant explains how Fabric IQ uses an ontology of entities, relationships and rules so agents understand your tables, starting from a documented Power BI semantic model. (summary from the issue)

## Packages and tools

- [GitHub Copilot](https://github.com/features/copilot) — GitHub's AI coding assistant and agents, pointed at mounted codebases · area: ai-llm
- [Git submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules) — Git feature for embedding one repository inside another at a fixed commit · area: utilities
- [Microsoft Fabric](https://www.microsoft.com/en-us/microsoft-fabric) — Microsoft's analytics platform; Fabric IQ adds a business ontology for AI grounding · area: databases-orms
- [Power BI](https://www.microsoft.com/en-us/power-platform/products/power-bi) — BI tool whose semantic models are the suggested base for Fabric IQ · area: utilities

## Worth learning next
- Set up a host repo with agent instructions and mount a legacy service as a submodule to study it safely.
- Learn how semantic layers (metric definitions, entity models) improve LLM answers over SQL data.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19edec8b04cb95)
