---
title: "Kimi K3's Sandbox Problem Finally Has an Open-Source Fix"
source: "Daily Dose of Data Science"
date: 2026-08-20
topic: ai-engineering
tags: [agent-sandboxes, agent-harness, agent-costs, microvms, context-engineering]
link: "https://blog.dailydoseofds.com/p/kimi-k3s-sandbox-problem-finally"
gmail_thread: "1a01c053c5f63bf9"
---

## Summary

Two parts. The first argues that an agent's token bill is set by its harness, not the model, because much of the spend is the model rereading earlier tool results; it lists four ways to keep prompts small and points to TrueFoundry's open-source TrueForge harness, which matched Claude Managed Agents' task count on DevRev's Enterprise-Bench with about a third of the tokens. The second explains why agent sandboxes need three properties at once (strong isolation, GPU access, forking a live environment), which Moonshot had to build custom infrastructure (AgentENV) for while training Kimi K3, and walks through smolvm, an open-source microVM runtime that offers all three, with install, network allow-listing, GPU flags and packing an environment into a portable artifact.

## Key takeaways

- Much of an agent's token bill is the model rereading old context: 400 CRM rows fetched at step 4 get re-read 15 more times by step 19. The harness controls two levers: how much context it carries forward and how often it calls the model.
- Four ways to stop prompt growth: load tool schemas on demand, offload large results to a file with a short preview, delegate long tool sequences to subagents that return one summary, and run tool chains in code that returns one joined table.
- On Enterprise-Bench, TrueForge and Claude Managed Agents completed the same tasks on the same model, but TrueForge used about a third of the tokens and about 40% fewer model calls (roughly 2.7x cheaper); with GLM-5.2 the whole run cost about $3.
- Containers share the host kernel, so an exploit in agent-written code reaches every workload on the box; most VM runtimes can't expose a GPU, and almost none can fork a running environment, which you need to explore several next steps from one point without replaying the run.
- smolvm gives each workload its own microVM that boots in under 200 ms (versus 15 to 30 s for a typical VM), runs OCI images without Docker, returns unused memory, and supports `--gpu` (Vulkan via the host) and `--cuda` (routes CUDA calls to the host NVIDIA driver).
- Network is off by default; `--net --allow-host registry.npmjs.org` allows only listed hosts. `smolvm pack create` produces a stub binary plus a `.smolmachine` file that recreates the exact environment elsewhere.
- Containers are still right for stateless services that don't run untrusted code; reach for microVMs when the workload runs untrusted code, needs a GPU in the sandbox or needs mid-run forking.

## Links

- [Introducing TrueForge: the open-source agent harness we run in production](https://www.truefoundry.com/blog/engineering/trueforge-open-source-agent-harness/) — TrueFoundry's announcement of its MIT-licensed harness, with the per-run Enterprise-Bench comparison against Claude Managed Agents. (not read: fetch limit)
- [TrueForge on GitHub](https://github.com/truefoundry/trueforge) — Code, task list and benchmark numbers for the harness. (not read: fetch limit)
- [AgentENV on GitHub](https://github.com/kvcache-ai/AgentENV) — Moonshot and kvcache-ai's open-sourced sandbox layer used for Kimi K3 agentic RL training, built on Firecracker microVMs with forking. (not read: fetch limit)
- [smolvm on GitHub](https://github.com/smol-machines/smolvm) — The microVM runtime walked through in the issue: isolation, GPU access and forking in one binary, Apache-2.0. (not read: fetch limit)

## Packages and tools

- [TrueForge](https://github.com/truefoundry/trueforge) — Open-source agent harness that controls prompt assembly and model-call frequency and breaks down token use by harness, skills, tools and messages. · area: ai-llm
- [smolvm](https://github.com/smol-machines/smolvm) — MicroVM runtime with sub-200 ms boot, OCI images, GPU/CUDA passthrough, host allow-lists, forking and portable packed environments. · area: devops-infra
- [AgentENV](https://github.com/kvcache-ai/AgentENV) — Distributed sandbox environments for agentic RL training, from the Kimi K3 work. · area: ai-llm
- [Firecracker](https://github.com/firecracker-microvm/firecracker) — Lightweight microVM monitor that AgentENV uses for isolation. · area: devops-infra
- [Claude Managed Agents](https://www.anthropic.com/) — Anthropic's hosted agent runtime, the baseline in the benchmark. · area: ai-llm
- [Enterprise-Bench](https://devrev.ai/) — DevRev's benchmark of multi-step enterprise tasks that pull and reconcile records across systems. · area: ai-llm

## Worth learning next

- Audit one of your own agents: log tokens per turn and see how much is replayed tool output; try offloading big results to files with a preview.
- Compare isolation levels (process, container, gVisor, microVM) and when each is enough for running agent-generated Node.js code.
- Try smolvm's `--allow-host` egress control as a defence against prompt-injected exfiltration.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/kimi-k3s-sandbox-problem-finally
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a01c053c5f63bf9)
