---
title: "Redesigning Tolaria and shipping Android!"
source: "Refactoring"
date: 2026-12-23
topic: llm-usage
tags: [ai-workflows, coding-agents, design-systems, feature-flags, mcp]
link: "https://refactoring.fm/p/redesigning-tolaria-and-shipping"
gmail_thread: "1a2a39ce1b5ddc47"
---

## Summary

The December instalment of Refactoring's monthly update on building Tolaria, the author's open-source app whose code is written by AI agents. The email covers the tooling that gates agent-written code and the reasoning behind a full desktop redesign: the old design had tokens for atoms but no mid-level components, so every big layout had to be reinvented. The agenda also lists the Android release, a real-device test farm on BrowserStack for agents, feature flags for alpha features and when the author skips the Kanban to work with the agent directly, but those sections are beyond the part the email shows (paywall cut).

## Key takeaways

- When agents write all the code, quality gates carry the weight: a code-health gate plus a remote MCP that lets the agents ask "what should we refactor first?" or "is last month's code healthy?", security and quality scanning, a prompt-injection monitor for agent runs, and CI running about 20 jobs in parallel (271 full validation runs on main in a month).
- A context tool that searches the codebase, ADRs, issue tracker and commit history together helps agents (and people) find why code is the way it is.
- A design system with only atomic tokens (colours, spacing, buttons) and no "molecules" makes every large layout feel arbitrary; adding a layer of composed abstractions is what made new views like Kanban and Calendar fit.
- A consistent physical metaphor (three stacked panels, lighter as they rise, selection lifting an item one level) gives rules for hard cases, such as Kanban columns that stack like cards instead of sliding under the sidebar.

## Links

- Tolaria — The author's free, open-source app built by AI agents, the subject of these monthly updates. (not read: from issue text; redirect-only link)
- For us, AI is finally delivering — Last month's update on where agent-driven development started paying off. (not read: from issue text; redirect-only link)
- Tolaria for mobile — October's update introducing the mobile app. (not read: from issue text; redirect-only link)
- Tolaria Alliance — The supporters' programme that keeps Tolaria free and open source. (not read: from issue text; redirect-only link)
- CodeScene remote MCP — CodeScene's MCP server that gives agents code-health reports on request. (not read: from issue text; redirect-only link)
- Codacy Agent Watch — A tool that flags signs of prompt injection in agent runs, useful for open-source projects. (not read: from issue text; redirect-only link)
- Atomic Design — Brad Frost's vocabulary of atoms, molecules and organisms that the author uses to explain what the old design lacked. (not read: from issue text; redirect-only link)

## Packages and tools

- [CodeScene](https://codescene.com/) — Code-health analysis used as a gate on agent-written code, now also queried by agents through a remote MCP. · area: devops-infra
- [Codacy](https://www.codacy.com/) — Code quality and security scanning; its new Agent Watch flags prompt-injection signals in agent runs. · area: security
- [Unblocked](https://getunblocked.com/) — Context search across code, ADRs, Linear, GitHub issues and commit history for agents and engineers. · area: ai-llm
- [CircleCI](https://circleci.com/) — CI running the project's gates in parallel across desktop, web and mobile. · area: devops-infra
- [BrowserStack](https://www.browserstack.com/) — Real-device cloud the author set up as a device farm for agents to test on. · area: testing

## Worth learning next

- What gates to put around agent-written backend code in your own repos: code-health checks, security scans and parallel CI.
- MCP servers that expose code-quality or repo context to coding agents.
- Feature flags for shipping unfinished agent-built features safely (the email's agenda item that the paywall cuts).

## Source

- Issue on the web: https://refactoring.fm/p/redesigning-tolaria-and-shipping
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a39ce1b5ddc47)
