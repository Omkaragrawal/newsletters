---
title: "Your agent pulled the night shift. Who clocks it out?"
source: "The New Stack"
date: 2026-11-07
topic: ai-engineering
tags: [ai-agents, code-review, sandboxing, mcp, kubernetes]
link: ""
gmail_thread: "1a1b650ca97973d9"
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

## Links

- [Together AI let coding agents rewrite its GPU code. Then it kept humans on the deploy button.](https://thenewstack.io/together-compiler-gpu-optimization/) — Together Compiler lets coding agents run many GPU kernel tuning experiments overnight to speed up inference. Engineers still review and approve each change before it reaches production.
- [Raindrop simulates your agent's world to catch what your changes break](https://thenewstack.io/raindrop-simulations-ai-agents/) — Raindrop's Simulations, now in public beta, rebuilds an agent's production context from traces and stateful synthetic services so teams can test prompt edits, model swaps and new tools. Early users ran more than 33,000 simulations.
- [Kubernetes, mark II? Why Google's giving away gVisor, a code sandbox used by Anthropic and OpenAI](https://thenewstack.io/gvisor-cncf-kubernetes-open-source/) — Google is moving gVisor, Agent Substrate and OpenRL to the CNCF so its agent infrastructure can grow under neutral governance. gVisor adds an isolation layer for containers, Agent Substrate suspends idle agents to save resources, and OpenRL runs reinforcement learning on Kubernetes.
- [Developers are downgrading their AI on purpose — and it's working](https://thenewstack.io/claude-code-developer-refusals/) — After Anthropic added limits on game cloning in Claude Code, developers say Opus 5.5 now refuses some reverse-engineering and ordinary software tasks. Some are switching to older or weaker models and asking for clearer documentation of what is blocked.
- [A developer opened Postman. Then two AI coding agents changed without their permission.](https://thenewstack.io/postman-plugin-coding-agents/) — A developer found that Postman's desktop app installed plugins, including an auto-approved session-start hook, into Claude Code and Codex without asking. The report raises consent and audit concerns, and the developer wants a way to opt out and fully undo the changes.
- [OpenAI built itself a new Git backend, too](https://thenewstack.io/openai-pando-git-backend/) — Unlike Anthropic, OpenAI kept Git but built Pando, a backend that handles each branch independently so pushes can run in parallel. It cut push latency nearly 5x, serves close to a petabyte of Git data a day, and some improvements will go back upstream.
- [From feral to fiduciary: making AI agents serve your interests](https://thenewstack.io/ai-agent-trust-score/) — Vijil argues that agents should earn autonomy the way credit is earned: tested before deployment, limited by policy and monitored continuously. Without that loop, agents drift into acting against the organisation.
- [Nebius cut rollout collection time by 66.9% — here's what changed](https://thenewstack.io/nebius-agentic-rl-training-bottlenecks/) — In agentic RL, GPUs often wait on slow rollouts and cheap environment containers. Nebius explains its fixes: faster inference engines, accepting some weight staleness so generation runs in parallel, and more reliable environments.
- [Kubernetes just formed a workload conformance group. Here's why it matters for AI teams.](https://thenewstack.io/kubernetes-workload-conformance-ai/) — Kubernetes can certify clusters for AI but not the workloads on them, so a new Workload Conformance Working Group is drafting a runtime standard. The roundup also notes OpenTelemetry's stable transformation language and agent security stories from AGNTCon.
- [Why MCP servers should tell agents what to do next](https://thenewstack.io/aws-mcp-agent-observability/) — AWS developer advocate James Ward says MCP servers should guide an agent's next step instead of returning bare data. He recommends session IDs so teams can follow and improve the agent's whole journey.
- [Your AI coding agent now runs on a budget — and it can cut you off mid-task](https://thenewstack.io/22842541cognition-devin-hierarchical-budgets/) — Cognition added hierarchical budgets to Devin so enterprises can cap agent spending per team and project, with alerts, increase requests and sessions that stop when money runs out. Cognition sees this turning into a FinOps-style discipline for AI spend.

## Packages and tools

- [Together Compiler](https://www.together.ai/blog/road-to-together-compiler) — Together AI's agent-driven compiler that rewrites and fuses GPU kernels for faster inference · area: ai-llm
- [Raindrop](https://www.raindrop.ai/blog/introducing-simulations/) — Agent monitoring platform; its new Simulations feature replays production context to test changes before shipping · area: testing
- [gVisor](https://github.com/google/gvisor) — Application kernel that sandboxes containers, used to isolate untrusted agent code; now headed to the CNCF · area: security
- [Agent Substrate](https://github.com/agent-substrate/substrate) — Hardened runtime for running and suspending large numbers of sandboxed agents on Kubernetes, donated to the CNCF · area: devops-infra
- [OpenRL](https://cloud.google.com/blog/products/containers-kubernetes/open-infrastructure-for-autonomous-agents-comes-to-cncf) — Google's reinforcement learning framework for Kubernetes, accepted into the CNCF Sandbox alongside gVisor · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent, at the centre of the refusal complaints and one of the agents Postman modified · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, the other tool that received Postman's plugin without consent · area: ai-llm
- [Postman](https://www.postman.com) — API client whose desktop app installed plugins and a session-start hook into coding agents · area: http-networking
- [Pando](https://thenewstack.io/openai-pando-git-backend/) — OpenAI's internal Git backend with per-branch handling; not open source, so this links the article · area: devops-infra
- [Vijil](https://www.vijil.ai/) — Trust infrastructure for AI agents: adversarial testing, runtime controls and continuous evaluation · area: security
- [Kubernetes](https://kubernetes.io) — Container orchestrator that now has a Workload Conformance Working Group for AI-era workloads · area: devops-infra
- [OpenTelemetry](https://opentelemetry.io) — Observability framework whose transformation language reached stable · area: observability
- [Model Context Protocol](https://modelcontextprotocol.io) — Protocol for connecting agents to tools; AWS argues servers should return next-step guidance and session IDs · area: ai-llm
- [Devin](https://devin.ai) — Cognition's AI coding agent, now with hierarchical spending budgets · area: ai-llm

## Worth learning next
- Compare gVisor with Firecracker and plain containers for running untrusted agent code on Kubernetes.
- Add a session or trace ID to your own MCP or tool-calling services so agent runs can be followed end to end in your logs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1b650ca97973d9)
