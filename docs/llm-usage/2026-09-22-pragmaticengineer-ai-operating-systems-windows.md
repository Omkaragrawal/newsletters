---
title: "How will AI change operating systems? Part 2: Windows"
source: "The Pragmatic Engineer"
date: 2026-09-22
topic: llm-usage
tags: [agent-security, sandboxing, mcp, local-llm, developer-tools]
link: "https://newsletter.pragmaticengineer.com/p/windows-and-ai"
gmail_thread: "1a0ca255ee94be48"
---

## Summary

A deep dive, based on interviews with Pavan Davuluri, Scott Hanselman and Logan Iyer, into how Microsoft is making Windows "agent-friendly" and trying to win back developers. It covers developer OS share, agent identity and the On Device Agent Registry for MCP servers, Microsoft Execution Containers (MXC) for sandboxing agent tools, Windows ML and built-in small models for local inference, and (beyond the email's cut-off) agent frameworks, developer-friendliness fixes, WSL and ARM hardware. The email is cut off at section 5, so later sections are not covered here.

## Key takeaways

- Developer share of Windows looks to be shrinking: macOS dominates at startups and Big Tech, and in a ~10,000-response poll of the newsletter's audience Windows came third behind macOS and Linux.
- Agents look like users at the OS level (long sessions, many programs, clipboard, UI), so Windows gives them their own Entra ID identities visible in Task Manager, and Defender is becoming "agent aware" to spot agents that do not self-register.
- The On Device Agent Registry (ODR) is a central place to register and discover local MCP servers, with connectors for File Explorer and Settings; reverse engineering suggests it proxies MCP traffic, which would give Windows a choke point to inspect payloads (unconfirmed by Microsoft).
- MXC spawns agent tools in sandboxes from JSON containment policies covering network, filesystem, UI and execution, choosing a level from process to session, WSL container, lightweight Hyper-V or full VM; it trades blast radius against start-up speed and already runs on Windows, Linux and macOS (using macOS seatbelt there).
- Windows ML wraps ONNX Runtime with vendor execution providers loaded on demand, avoiding DirectML's six-month driver-update bottleneck and covering GPUs, NPUs and CPUs.
- Built-in small models (Aion-1.0-Instruct in Edge via the Prompt API) let apps add features like sentiment analysis without paying per token, and enable hybrid setups where simple jobs run locally and hard ones go to a frontier model; a pre-release Surface with NVIDIA GPUs ran Qwen locally at about 40 tokens/s with GitHub Copilot.

## Links

- [How will AI change operating systems? Part 2: Windows](https://newsletter.pragmaticengineer.com/p/windows-and-ai) — The full deep dive; the email stops at section 5 (not read: from issue text).
- Part 1 on Ubuntu and AI, Statcounter OS share, the JetBrains developer survey, ODR and MXC docs, Origin Technology's ODR research, Windows ML, DirectML, ONNX, execution providers and the Prompt API sample — sources the article links (not read: from issue text; only redirect links in the email).

## Packages and tools

- [ONNX Runtime](https://onnxruntime.ai/) — Cross-platform runtime for ONNX models that Windows ML wraps · area: ai-llm
- [Windows Subsystem for Linux](https://learn.microsoft.com/windows/wsl/) — Embedded Linux on Windows that Microsoft is leaning on to win developers back · area: devops-infra
- [Microsoft Entra ID](https://www.microsoft.com/security/business/identity-access/microsoft-entra-id) — Identity service used to give local agents their own identities · area: security
- [Microsoft Intune](https://www.microsoft.com/security/business/microsoft-intune) — Device management product that will manage MXC policies across fleets · area: devops-infra
- [GitHub Copilot](https://github.com/features/copilot) — Coding assistant shown running against a local Qwen model · area: ai-llm

## Worth learning next

- Sandbox the shell and file tools of a coding agent you run (containers or OS sandboxes) with explicit network and filesystem policies.
- Try ONNX Runtime for a small local model behind a Node.js feature to compare cost and latency with a hosted API.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/windows-and-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ca255ee94be48)
