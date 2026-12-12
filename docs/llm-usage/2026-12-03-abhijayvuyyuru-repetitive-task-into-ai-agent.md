---
title: "My Playbook to Turn One Repetitive Task Into Your First AI Agent (Steal These 4 Prompts)"
source: "AI Action Letter (Abhijay Vuyyuru)"
date: 2026-12-03
topic: llm-usage
tags: [agents, prompting, agent-skills, definition-of-done, workflows]
link: "https://abhijayvuyyuru.substack.com/p/my-playbook-to-turn-one-repetitive"
gmail_thread: "1a23a734cd829f73"
---

## Summary

A practical "delegation loop" for turning a repeated task into a reusable agent skill: have the model interview you to write a playbook (SKILL.md), save reusable templates into a files folder with an index, and add a verifiable definition of done the agent must check and report against. A weekly sales recap is used as the worked example, including a deliberately broken run. The sponsored second half maps the same structure onto Microsoft Copilot Studio.

## Key takeaways

- Prompt the model to interview you one question at a time (at least eight questions) about triggers, inputs, steps, decision rules, done checks, past edge cases and what bad output looks like before it writes anything.
- Playbook sections: purpose, when to use, inputs, numbered steps, explicit "if X then Y" decisions, definition of done, edge cases.
- Save reusable approved artefacts (templates with placeholders plus one filled example) and keep an INDEX.md; never store secrets or unapproved drafts.
- Definition of done = 5-10 checks with observable evidence (numbers traced to source rows, counts, links). The agent reports Pass/Fail/Unverified per check and stops for review if more than two fail.
- Test both a clean case and a case that should halt (e.g. a missing region must be flagged, not treated as zero); when the agent gets it wrong, fix the rule in the playbook and rerun both.
- Production wiring ideas: event triggers on new inputs, tools limited to creating review drafts, approval before sending, and an idempotency key (e.g. reporting week) so retries do not create duplicates.

## Links

- [Power Platform Community Conference 2026 overview](https://www.microsoft.com/en-us/copilot/blog/2026/09/03/ppcc-2026-bringing-ai-and-your-business-processes-together/) — Microsoft's preview of its October 2026 Las Vegas conference, pitching Copilot, Copilot Studio, Power Apps and Dataverse together for whole business processes, with keynotes, a full-day workshop and an NFL dashboard case study.
- [Microsoft Copilot Studio](https://www.microsoft.com/en-us/copilot/products/copilot-studio) — Product page for Microsoft's platform for building and managing AI agents and workflows, either by describing them in plain language or through a visual designer.
- [Add an existing skill (skill upload guide)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing) — How to upload a SKILL.md, alone or in a ZIP, with name and description front matter to a Copilot Studio agent, swap or download it later, and fix common load errors such as bad YAML or duplicate names.
- [Event triggers (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-add-event-trigger) — Preview docs for letting an autonomous agent start by itself on events such as a new SharePoint item, an incoming email or a schedule, then testing and publishing it.
- [Workflows as tools (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/tools-add-workflow) — Preview docs for giving an agent a multi-step workflow, like an approval flow, as a callable tool; connector steps run with the calling user's own connections and permissions.
- [Microsoft Power Platform](https://www.microsoft.com/power-platform) — Overview of Microsoft's low-code suite for apps, agents and automations with built-in governance, covering Power Apps, Power Automate, Power BI, Power Pages, Dataverse and Copilot Studio.
- [Power Apps canvas apps](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/getting-started) — Introduction to canvas apps: drag-and-drop business apps built without code, from scratch, with Copilot or from data like Dataverse, SharePoint or Excel, that run in browsers and on mobile.
- [Power Automate approvals](https://learn.microsoft.com/en-us/power-automate/get-started-approvals) — Getting started with approval steps in flows, including "Start and wait for an approval", its response types, prerequisites such as Dataverse, and answering from Outlook, Teams or the action center.
- [Add a connected agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-agent-connected) — How a primary Copilot Studio agent can hand specific tasks to another published agent, with the sharing and authentication rules for restricted data and how routing and testing work.

## Packages and tools

- [Microsoft Copilot Studio](https://www.microsoft.com/en-us/copilot/products/copilot-studio) — Low-code agent builder; the sponsored half of the post maps the playbook and its checks onto Copilot Studio skills, triggers and tools. · area: ai-llm
- [Power Platform](https://www.microsoft.com/power-platform) — Microsoft's low-code suite that hosts Copilot Studio, Power Apps and Power Automate with shared governance. · area: devops-infra
- [Power Apps](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/getting-started) — Low-code canvas apps, one of the Power Platform pieces the sponsored section points to for building around an agent. · area: frontend-ui
- [Power Automate](https://learn.microsoft.com/en-us/power-automate/get-started-approvals) — Flow automation with approval steps, which fits the post's advice to require human approval before anything is sent. · area: messaging-queues

## Worth learning next

- Writing Agent Skills (SKILL.md) for your own repeated engineering tasks, such as release notes or incident summaries.
- Designing verifiable acceptance checks for agent output in CI.

## Source

- Issue on the web: https://abhijayvuyyuru.substack.com/p/my-playbook-to-turn-one-repetitive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23a734cd829f73)
