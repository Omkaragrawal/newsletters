---
title: "Which Open Source Tools Can Help Us with Vibe Coding in Cybersecurity?"
source: "SecPro"
date: 2026-06-12
topic: security
tags: [vibe-coding, appsec, coding-agents, local-llms, ollama]
link: "https://secpro.substack.com/p/which-open-source-tools-can-help"
gmail_thread: "19ebcadf92f47378"
---

## Summary

A survey of open-source tools security teams can use for AI-assisted ("vibe") coding while keeping control of their code and data. It argues open source matters in security work because the tools can be audited, self-hosted and wired into existing identity, logging and scanning controls. It walks through OpenHands as an autonomous coding agent, Continue and Aider as human-in-the-loop IDE and terminal assistants, Open Interpreter for running operational tasks, Ollama for local models, and AutoGen, LangGraph and CrewAI for multi-agent security workflows. It closes with the risks (insecure generated code, and AI IDEs as an attack surface) and a review pipeline that keeps generated code inside the normal secure development lifecycle.

## Key takeaways

- Treat AI coding tools as attack surface: research on AI-assisted IDEs found prompt injection paths, data leakage and remote code execution, so evaluate the tools themselves, not only their output.
- Generated code goes through the same gates as human code: SAST, dynamic analysis, dependency scanning, manual review and threat modelling, then CI policy checks before deploy.
- A staged workflow works: AI drafts, developers review the architecture, scanners run, peers check security assumptions, CI enforces policy, and only then deploy.
- Pick the autonomy level per task: an autonomous agent (OpenHands) for multi-step builds in a sandbox, a collaborative assistant (Continue in the IDE, Aider in the terminal with every change in Git) when humans must own each edit.
- Local models via Ollama keep repositories and prompts inside the organisation, often the only workable route in regulated sectors such as finance, health and defence.
- Tools that execute commands on your machine (Open Interpreter) need permission boundaries, sandboxing and audit logs before use.

## Links

- [Secure Software Development Practices for Generative AI and Dual-Use Foundation Models (NIST SP 800-218A)](https://csrc.nist.gov/pubs/sp/800/218/a/final) — NIST's SSDF community profile that adds AI-specific practices to secure software development; the article leans on it for fitting AI workflows into existing SDLC controls. (not read: fetch limit)
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents](https://arxiv.org/abs/2407.16741) — The OpenHands paper describing sandboxed execution, tool use, multi-agent coordination and benchmark-driven evaluation. (not read: fetch limit)
- Other references (The OpenHands Software Agent SDK, 2025; Alwageed and Khan on generative AI in secure coding, 2025; Díaz Ferreyra et al. on security concerns in AI coding assistants, 2026; a study on vulnerabilities in model-generated code; a talk on agentic network operations) came only as tracking redirects. (not read: failed)

## Packages and tools

- [OpenHands](https://github.com/OpenHands/OpenHands) — Open-source autonomous coding agent that writes code, runs commands and browses docs in a sandbox · area: ai-llm
- [Continue](https://github.com/continuedev/continue) — Open-source AI assistant for VS Code and JetBrains that works with local or hosted models · area: ai-llm
- [Aider](https://github.com/Aider-AI/aider) — Terminal AI pair programmer that edits files in a Git repo and commits each change · area: ai-llm
- [Open Interpreter](https://github.com/openinterpreter/open-interpreter) — Natural-language interface that runs code and commands on the local machine · area: ai-llm
- [Ollama](https://ollama.com/) — Runs LLMs on local hardware behind a simple API · area: ai-llm
- [AutoGen](https://github.com/microsoft/autogen) — Microsoft's multi-agent framework · area: ai-llm
- [LangGraph](https://github.com/langchain-ai/langgraph) — Graph-based framework for stateful agent workflows · area: ai-llm
- [CrewAI](https://github.com/crewAIInc/crewAI) — Framework for role-based teams of agents · area: ai-llm

## Worth learning next

- Adding SAST and dependency scanning gates for AI-generated code in a Node.js CI pipeline
- Running a local model with Ollama behind a coding assistant for sensitive repos
- NIST SSDF (SP 800-218/218A) practices for AI-assisted development

## Source

- Issue on the web: https://secpro.substack.com/p/which-open-source-tools-can-help
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ebcadf92f47378)
