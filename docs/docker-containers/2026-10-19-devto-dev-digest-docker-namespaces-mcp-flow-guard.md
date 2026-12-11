---
title: "What was your win this week?! | DEV Digest"
source: "DEV Digest"
date: 2026-10-19
topic: docker-containers
tags: [docker, linux, prompt-injection, mcp, prompting, digest]
link: ""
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

## Worth learning next

- Try `unshare` and cgroup v2 limits by hand to see what Docker sets up for a container
- Guarding MCP tool calls in a Node.js agent: allowlisted destinations and data-flow checks
