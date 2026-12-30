---
title: "How I AI: Inside Microsoft's bet on AI coworkers + Loom's AI playbook"
source: "Lenny's Newsletter (How I AI)"
date: 2026-12-28
topic: llm-usage
tags: [coding-agents, agent-skills, evals, enterprise-ai, context-engineering, prototyping]
link: "https://www.lennysnewsletter.com/p/how-i-ai-inside-microsofts-bet-on"
gmail_thread: "1a2bd6a4df08bbaa"
---

## Summary

Two How I AI episodes. Microsoft's Copilot EVP Jacob Andreou explains how the team fixed a product that wasn't meeting the bar: evals and core quality first, then context (Work IQ) over raw model intelligence, Copilot working inside full Office, and Copilot Code letting non-developers build apps in a secure cloud tenant. Loom's Zach Waugh and Rick Messer describe rebuilding an eight-year-old Electron app as a native Mac app in six weeks with Codex and Cursor, with debug panels, designers opening PRs, agents handling merge conflicts and debugging runbooks turned into reusable skills.

## Key takeaways

- Turn debugging runbooks into agent skills: Loom has a skill that takes a recording link and finds the failure in Datadog, plus a daily Sentry crash report and version-based failure triage, and support staff can run them too. This is a direct pattern for on-call work.
- Agents can own merge conflicts: one Loom engineer hasn't resolved a conflict by hand in a year; if one agent gets stuck, try another model or a fresh thread. Big PRs still hurt, though: one sat 30 days unmerged until it was split.
- Build the debug panel before the polish: expose live controls in the real app so designers tune it directly, then screenshot the settings (or a copy-values button) as a precise prompt for the agent.
- Make contribution a one-step setup (download, press Run) so PMs and designers open pull requests instead of tickets; treat Figma as a reference, with production code as the source of truth.
- For workplace AI, context beats intelligence: Microsoft's Work IQ maps how work actually flows (the "work chart"), and the team earned the right to innovate by fixing evals, quality and function-level workflows first.
- Highly autonomous agents are thrilling at home and hard at work; for non-developers, Copilot Code runs in the company's cloud tenant instead of on local machines to limit risk.

## Links

### Inside Microsoft's bet on AI coworkers (Jacob Andreou)

- [How Microsoft Fixed Copilot: Work IQ, Enterprise AI Evals, and Context](https://www.chatprd.ai/how-i-ai/how-microsoft-fixed-copilot-work-iq-enterprise-ai-evals) — Blog recap of the episode: how evals, context and Office integration turned Copilot around. (not read: from issue text)
- [How to Build a 3-Tier Enterprise AI Eval Ladder with Microsoft Copilot](https://www.chatprd.ai/how-i-ai/workflows/enterprise-ai-eval-ladder-microsoft-copilot) — Workflow walkthrough for layering evaluations for enterprise AI. (not read: from issue text)
- [Turn Recurring Reports into Live Dashboards with Microsoft Copilot and Power BI](https://www.chatprd.ai/how-i-ai/workflows/microsoft-copilot-power-bi-live-dashboard) — Replacing emailed PDF reports with a live dashboard built through Copilot. (not read: from issue text)
- [How to Co-Edit Microsoft Word and Office Documents with Copilot](https://www.chatprd.ai/how-i-ai/workflows/co-edit-microsoft-word-office-documents-copilot) — Editing the same document with Copilot while colleagues use standalone Word. (not read: from issue text)

### Inside Loom's AI playbook: Codex, Cursor, and tiny teams

- [How Loom Rebuilt Its Native Mac App With a 3-Person AI-Native Team](https://www.chatprd.ai/how-i-ai/how-loom-rebuilt-native-mac-app-ai-native-team) — Blog recap of the six-week native rebuild. (not read: from issue text)
- [How to Design UI in Code with Cursor Using Figma as a Visual Reference](https://www.chatprd.ai/how-i-ai/workflows/design-ui-in-code-cursor-figma-reference) — Pasting Figma component links into agent prompts to build UI in code. (not read: from issue text)
- [How to Build an AI-Generated Debug Panel for Live UI Tuning with Claude](https://www.chatprd.ai/how-i-ai/workflows/ai-debug-panel-live-ui-tuning-claude) — Having an agent generate in-app controls for tuning UI values live. (not read: from issue text)
- [How to Build an AI Diagnostic Skill for Datadog Logs and Production Bugs](https://www.chatprd.ai/how-i-ai/workflows/ai-diagnostic-skill-datadog-logs-production-bugs) — Packaging a production-bug investigation into a reusable agent skill over Datadog logs. (not read: from issue text)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used at Loom for building features and resolving merge conflicts. · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor used to turn Figma designs into production code. · area: ai-llm
- [Datadog](https://www.datadoghq.com/) — Observability platform queried by Loom's diagnostic agent skill. · area: observability
- [Sentry](https://sentry.io/) — Error and crash tracking behind Loom's daily crash report skill. · area: observability
- [Figma](https://www.figma.com/) — Design tool used as the visual reference for agent prompts. · area: frontend-ui

## Worth learning next

- Writing an agent skill that turns your own incident runbook (CloudWatch or Datadog log queries) into a repeatable investigation.
- A layered eval setup for an LLM feature: unit-level checks, workflow-level tests and real-user quality review.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-inside-microsofts-bet-on
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bd6a4df08bbaa)
