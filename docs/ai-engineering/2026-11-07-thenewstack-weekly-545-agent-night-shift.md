---
title: "Your agent pulled the night shift. Who clocks it out?"
source: "The New Stack"
date: 2026-11-07
topic: ai-engineering
tags: [ai-agents, code-review, sandboxing, mcp, kubernetes]
link: ""
---

## Summary
Issue 545 of The New Stack weekly asks who approves code that coding agents produce overnight. Together AI lets agents tune GPU kernels through experiments but keeps a human reviewer, Raindrop is working on deciding whether an agent's change is safe to ship, and Google has donated the gVisor sandbox to the CNCF. The essential reads cover developers choosing weaker models on purpose, a desktop app that installed plugins into coding agents without asking, OpenAI's new Git backend, Kubernetes' new workload conformance group, and an AWS episode on MCP server design.

## Key takeaways
- Coding agents create a new kind of approval work: the time saved on writing code moves into deciding what is safe to merge.
- gVisor, already used to isolate code execution by large AI labs, is now under neutral CNCF governance, which makes it easier for smaller teams to sandbox agents.
- Tools that silently change agent configuration (as reported with a desktop API client) show why agent setups need permission controls and audit trails.
- OpenAI's Pando Git backend reportedly cut push latency about 5x while serving close to a petabyte of Git data a day.
- Nebius found agentic RL rollouts are often bottlenecked by slow, cheap containers while GPUs sit idle.
- AWS argues MCP servers should suggest the agent's next step in each response, and recommends a session ID parameter to stitch tool calls into one traceable journey.

## Worth learning next
- Compare gVisor with Firecracker and plain containers for running untrusted agent code on Kubernetes.
- Add a session or trace ID to your own MCP or tool-calling services so agent runs can be followed end to end in your logs.
