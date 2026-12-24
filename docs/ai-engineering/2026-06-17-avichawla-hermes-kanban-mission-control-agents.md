---
title: "Hermes Kanban: Mission Control for your Agents"
source: "Daily Dose of Data Science"
date: 2026-06-17
topic: ai-engineering
tags: [multi-agent, agent-orchestration, claude-code, agent-skills, cli-tools, ai-security]
link: "https://blog.dailydoseofds.com/p/hermes-kanban-mission-control-for"
gmail_thread: "19ed25f4a4985775"
---

## Summary

The authors build a four-agent software team (project manager, backend developer, frontend developer, tester) driven from Telegram and coordinated through a shared Kanban board: the PM splits a goal into linked tasks, and each agent writes a hand-off summary that the next agent reads before starting. The backend agent kept exhausting its context tracking tables and endpoints until they gave it InsForge as a skill. The issue then lists twelve CLI integrations worth adding to Claude Code, and opens with a sponsored AWS segment arguing AI security belongs in the infrastructure layer.

## Key takeaways

- A shared task board with written hand-off notes is what turns separate agents into a team: the frontend agent reads the API shape from the backend agent's summary instead of guessing, and the tester knows exactly what to verify.
- Backend work from scratch was the failure point: an agent improvising database, auth, storage and functions burned its context remembering what it had created. Giving it a structured backend platform plus a step-by-step skill made it reliable.
- Prompt filtering only governs what goes into a model, not where the data goes; a prompt with patient or financial data leaves your boundary and may sit in provider logs. Enforce scope with IAM, VPC isolation, encryption and audit logging so every new AI feature inherits them (sponsor framing, but the point holds).
- Useful agent CLIs: GitHub (issues, PRs, Actions), Stripe (forward live webhooks and fire real payment events), Playwright (real browser UI tests), E2B (throwaway VM for agent-written code), CodeRabbit (review before a PR), Unsloth (fast local LoRA/QLoRA), ffmpeg.

## Links

- InsForge agent-native backend and the full Kanban demo write-up on X were only reachable through tracking links; the InsForge repo is listed below. (not read: failed)
- The issue's deep dive on how Claude Code's harness, `.claude/` folder, hooks, skills and subagents fit together was only reachable through a tracking link. (not read: failed)
- The AWS resources page for AI-native SaaS is a sponsor link and is not included.

### From the author's course list

- The same Daily Dose crash-course list as other issues (MCP, agents, RAG, quantisation, conformal prediction, causality, federated learning, model compression); see the [satellite tracker issue](../llm-usage/2026-06-16-avichawla-satellite-tracker-claude-code.md) for the links.

## Packages and tools

- [InsForge](https://github.com/InsForge/insforge) — Open-source agent-native backend (database, auth, storage, edge functions, hosting, AI gateway) used as the backend agent's skill. · area: devops-infra
- [Bright Data CLI](https://github.com/brightdata/cli) — Terminal access to live search, page fetching and prompt-built scrapers with proxies and unblocking. · area: cli-terminal
- [E2B](https://github.com/e2b-dev/E2B) — Isolated cloud VMs to run agent-generated code and return output. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Faster, lower-VRAM LoRA/QLoRA fine-tuning with GGUF export. · area: ai-llm
- [GitHub CLI](https://github.com/cli/cli) — Lets the agent work issues, PRs, Actions and releases. · area: cli-terminal
- [Stripe CLI](https://github.com/stripe/stripe-cli) — Forwards live webhooks and triggers payment events for local testing. · area: cli-terminal
- [Playwright](https://github.com/microsoft/playwright) — Cross-browser automation for UI tests driven by the agent. · area: testing
- [CodeRabbit](https://www.coderabbit.ai/) — AI code review of local changes before a PR. · area: ai-llm
- [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli) — Pull models, run training and push fine-tuned versions from the terminal. · area: ai-llm
- [FFmpeg](https://ffmpeg.org/) — Cut, convert and extract audio or video in one command. · area: utilities

## Worth learning next

- Try the Stripe CLI webhook forwarding with your payment-gateway integration tests so an agent can exercise real event flows.
- Design hand-off notes (what was built, contracts, what to verify) as a structured file for multi-agent work in your own repo.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hermes-kanban-mission-control-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed25f4a4985775)
