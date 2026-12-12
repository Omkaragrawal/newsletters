---
title: "What was your win this week?! | DEV Digest"
source: "DEV Digest"
date: 2026-10-19
topic: docker-containers
tags: [docker, linux, prompt-injection, mcp, prompting, digest]
link: ""
gmail_thread: "1a154c2d95bd7b7a"
---

## Summary

A weekly DEV Community digest that links community posts, each with a short summary. The most technical items are a walkthrough of how Docker isolates containers with Linux namespaces and cgroups, and a post on a runtime "flow guard" for MCP tool calls whose security audit found several bypasses. Other entries cover ten practical prompting techniques, using a coding agent to automate Angular version upgrades, and a new-tab browser extension for DEV. The digest only has short summaries, so the details are in the linked posts.

## Key takeaways

- Docker containers are not virtual machines: they are ordinary host processes isolated by kernel features.
- Namespaces isolate what a process can see (process IDs, networking, hostnames and other identifiers); cgroups limit CPU, memory and process counts, which is what stops a fork bomb from taking down the host.
- Static detection is limited against prompt injection in agents; runtime checks at the tool-call boundary help when an agent mixes untrusted input with private data.
- The flow-guard audit found bypasses that led to tighter policy enforcement, stricter validation of destinations and better handling of error states.
- Prompting techniques from academic courses (zero-shot through multi-turn workflows) can be applied to everyday code generation and documentation.
- A purpose-built coding agent handled multi-version framework upgrades, dependency updates and build checks across several open-source repos.

## Links

- [What was your win this week?!](https://dev.to/devteam/what-was-your-win-this-week-36am) — The DEV team's weekly retro thread, where members post something they are proud of from the past week. Any size of win counts, from a new job or project to a recipe that finally worked.
- [10 Prompting Techniques My Deep Learning Exam Taught Me (That I Actually Use Now)](https://dev.to/dj29/10-prompting-techniques-my-deep-learning-exam-taught-me-that-i-actually-use-now-43h0) — Names ten techniques developers often use without knowing it, including zero-shot, few-shot, chain-of-thought, tree-of-thought, role prompts, least-to-most and multi-turn prompting. The advice is to combine several of them for better results.
- [A flow guard for MCP: what AgentDojo measured, and what our security audit found](https://dev.to/alexar76/a-flow-guard-for-mcp-what-agentdojo-measured-and-what-our-security-audit-found-2ckm) — The authors of the WARDEN MCP scanner added checks at the tool-call boundary of a Claude Code plugin, aimed at the "lethal trifecta" of outside text, private data and a way to send data out. Pre-audit AgentDojo runs let none of 584 delivered attack actions through, and a later audit found seven bypasses that were fixed but not re-benchmarked.
- [What Are Your Chances of Surviving Resident Evil Based on Your Tech Job?](https://dev.to/xulingfeng/what-are-your-chances-of-surviving-resident-evil-based-on-your-tech-job-4b9o) — A light-hearted post that rates how QA, backend, frontend, DevOps/SRE and security engineers would fare in a zombie outbreak, based on their work habits. The author, a QA engineer, gives themselves a 50% chance.
- [I Built a New Tab Extension for DEV](https://dev.to/sizzlebop/i-built-a-new-tab-extension-for-dev-4kmm) — DEV Tab is an open-source Chrome and Firefox extension that turns the new tab page into a DEV feed with tag filters, keyboard navigation and offline caching. Connecting a DEV account adds a personal stats dashboard, and the API key stays in local storage.
- [How Docker Works Under the Hood: Watch Namespaces Isolate a Container and cgroups Stop a Fork Bomb](https://dev.to/devopsdaily/how-docker-works-under-the-hood-watch-namespaces-isolate-a-container-and-cgroups-stop-a-fork-bomb-2k22) — Shows that a container is a normal Linux process: namespaces control what it can see and cgroups cap what it can use. It follows a docker run command from the CLI through dockerd, containerd and an OCI bundle to the kernel, with simulators for namespace isolation and a fork bomb hitting a process limit.
- [I Vibe-Coded My Way Out of Angular Upgrades](https://dev.to/gramli/i-vibe-coded-my-way-out-of-angular-upgrades-4fkh) — The author built an "Angular Update Skill" for Codex that follows the official update guide, works on a separate Git branch and runs migrations. Keeping package.json and the lockfile in sync and npm publishing issues needed fixes before it upgraded three open-source projects.

## Packages and tools

- [Docker](https://www.docker.com) — Container platform whose CLI and dockerd daemon drive container creation · area: devops-infra
- [containerd](https://github.com/containerd/containerd) — Container runtime that dockerd hands work to before the kernel sets up namespaces and cgroups · area: devops-infra
- [Linux namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html) — Kernel feature that limits what processes, networks and hostnames a process can see · area: runtime
- [cgroups](https://man7.org/linux/man-pages/man7/cgroups.7.html) — Kernel feature that caps CPU, memory and process counts for a group of processes · area: runtime
- [AgentDojo](https://github.com/ethz-spylab/agentdojo) — Benchmark of agent tasks with prompt-injection attacks, used to measure the flow guard · area: security
- [WARDEN](https://dev.to/alexar76/a-flow-guard-for-mcp-what-agentdojo-measured-and-what-our-security-audit-found-2ckm) — MCP security scanner and Claude Code hook plugin that checks tool calls for risky data flows · area: security
- [Model Context Protocol](https://modelcontextprotocol.io) — Protocol for connecting agents to tools, the target of the flow guard · area: ai-llm
- [Angular](https://angular.dev) — Frontend framework whose version upgrades the Codex skill automates · area: frontend-ui
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used to build and run the Angular update skill · area: ai-llm
- [WXT](https://wxt.dev) — Framework for building browser extensions, used for DEV Tab · area: build-tooling

## Worth learning next

- Try `unshare` and cgroup v2 limits by hand to see what Docker sets up for a container
- Guarding MCP tool calls in a Node.js agent: allowlisted destinations and data-flow checks

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a154c2d95bd7b7a)
