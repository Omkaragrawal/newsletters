---
title: "The Security Architecture of GitHub Agentic Workflow"
source: "ByteByteGo"
date: 2026-04-20
topic: security
tags: [agent-security, github-actions, sandboxing, secrets-management, prompt-injection, ci-security]
link: "https://blog.bytebytego.com/p/the-security-architecture-of-github"
gmail_thread: "19dab88f10d4eb7b"
---

## Summary

ByteByteGo explains how GitHub secured Agentic Workflows, which run AI agents inside GitHub Actions to triage issues, open PRs and do maintenance unattended. The design starts from the assumption that the agent is already compromised by prompt injection and will try to read secrets, exfiltrate them through public objects or spam the repo. It covers three independent layers (substrate, configuration, planning), a container topology that keeps the agent secretless, a "safe outputs" pipeline that vets every write, logging at every trust boundary, and the trade-offs of being strict by default.

## Key takeaways

- Agents break CI/CD's shared-trust-domain assumption: deterministic steps can safely share secrets, files and network, but a prompt-injected agent with shell access can read config, SSH keys, /proc and logs for tokens, then leak them through an issue comment or PR.
- Keep agents secretless by architecture: the agent sits on a private network; internet goes through a firewall container, MCP tools through a gateway container that alone holds the GitHub token, and LLM calls through an API proxy that adds the model key, so the agent never touches a credential.
- To give the agent every compiler and tool without secrets, mount the host filesystem read-only at /host, overlay sensitive paths with empty tmpfs mounts, and chroot the agent into /host; this container pattern is reusable outside agents.
- Safe outputs: the agent reads GitHub through a read-only MCP server and can only stage writes in a buffering MCP server; after it exits, a deterministic pipeline checks each write against an author-defined type allowlist, enforces quantity caps (for example at most three PRs per run), and sanitises content for leaked secrets, URLs and moderation issues before anything is committed.
- Log at every boundary (firewall destinations, proxy request metadata, gateway tool calls, env-var reads inside the agent container): each observation point can later become a control point.
- This is damage containment, not prevention; prompt injection remains unsolved, deterministic vetting only catches anticipated patterns, and strict-by-default costs flexibility (Claude Code and Gemini CLI make sandboxing opt-in, Codex cloud instead strips secrets after a setup phase and disables internet by default).

## Links

- [Under the hood: Security architecture of GitHub Agentic Workflows](https://github.blog/ai-and-ml/generative-ai/under-the-hood-security-architecture-of-github-agentic-workflows/) — GitHub Engineering's original post that this article summarises, with the threat model, container topology and safe outputs design. (not read: fetch limit)
- [GitHub Agentic Workflows architecture docs](https://github.github.com/gh-aw/introduction/architecture/) — Project documentation for gh-aw's security architecture (found by search). (not read: fetch limit)

## Packages and tools

- [gh-aw (GitHub Agentic Workflows)](https://github.com/github/gh-aw) — Runs AI agents in GitHub Actions from compiled workflow definitions with firewall, MCP gateway and safe outputs. · area: devops-infra
- [GitHub MCP server](https://github.com/github/github-mcp-server) — MCP server for GitHub; used read-only here, with a lockdown mode. · area: ai-llm
- [WorkOS CLI](https://www.npmjs.com/package/workos) — Sponsor tool: `npx workos` runs an agent that writes an auth integration, plus `seed` and `doctor` commands. · area: security

## Worth learning next

- For any agent you run in CI, list every secret visible in its environment and move each behind a proxy or gateway that adds it on the agent's behalf.
- Apply the safe-outputs idea to your own backend agents: stage writes, then validate type, count and content deterministically before executing them.
- Try the read-only host mount plus tmpfs masking plus chroot pattern in a Docker setup for running untrusted build steps.

## Source

- Issue on the web: https://blog.bytebytego.com/p/the-security-architecture-of-github
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dab88f10d4eb7b)
