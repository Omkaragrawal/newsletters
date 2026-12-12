---
title: "How I AI: How this founder built a better Duolingo with Codex"
source: "Lenny's Newsletter (How I AI)"
date: 2026-11-09
topic: llm-usage
tags: [coding-agents, ai-agents, prompting, voice-ai]
link: "https://www.lennysnewsletter.com/p/how-i-ai-how-this-founder-built-a"
gmail_thread: "1a1c10f44ba3c84a"
---

## Summary
This How I AI episode features a founder who built Mural, an immersive AI language tutor, as native iOS and Android apps using Codex despite never writing Swift or Kotlin. He describes how product-style prompting, design direction and a real-time voice model made the app possible, and how he runs his 25-person company with a team of role-based AI agents connected to his work tools. The episode also covers building small custom internal systems of record with AI on top.

## Key takeaways
- When agents write the code, the stack can follow the product goal (native Swift and Kotlin) rather than the developer's existing skills.
- Writing prompts as epics and user stories tied to user problems gives coding agents clearer goals and better results.
- Real-time voice models are now good enough for products, but a 30-minute session still costs a few dollars.
- Giving agents clear names and job roles makes delegation easier to reason about.
- Agent usefulness comes from access to real tools (calendar, docs, issue tracker, CRM) more than longer prompts, while keeping banking and customer data off-limits.
- As models improve, many custom skills become unnecessary; durable ones encode real expertise.
- When an agent stalls, start a fresh session, break the task into steps, and add a reviewer pass.

## Links

### Blog and workflow walkthroughs

- [William Imoh Built a Norwegian Tutor That Refuses to Speak English](https://www.chatprd.ai/how-i-ai/william-imoh-built-a-norwegian-tutor-that-refuses-to-speak-english) — Episode write-up: the founder used Codex to build a voice app that corrects his Norwegian and will not switch to English, and runs his company with role-based agents; it suggests copying his precise product briefs while being careful with broad permissions and automated candidate ranking. The page names the app Muro, while the email says Mural.
- [Create an Immersive AI Language Tutor](https://www.chatprd.ai/how-i-ai/workflows/create-an-immersive-ai-language-tutor) — Step-by-step runbook for a voice-first tutor that speaks only the target language, corrects mistakes inside the conversation and refuses to fall back to the learner's language, built with Codex and a real-time voice model.
- [How to Manage Business Operations with Role-Based AI Agents](https://www.chatprd.ai/how-i-ai/workflows/how-to-manage-business-operations-with-role-based-ai-agents) — Runbook for a set of specialised agents, each in its own project with its own duties and coordinated by a chief-of-staff agent: inventory responsibilities, assign roles, grant tool access with human oversight, then test on a context-rich task.
- [Build a Native Mobile App with AI and Clear Product Direction](https://www.chatprd.ai/how-i-ai/workflows/build-native-mobile-app-ai-product-direction) — Runbook for building a native app with Codex: write a detailed kickoff prompt, critique the first build as a product owner, refine the look with specific visual language, and keep an experienced reviewer for architecture, security and testing.

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding agent, used to build the native iOS and Android apps without prior Swift or Kotlin experience. · area: ai-llm
- [Swift](https://developer.apple.com/swift/) — Apple's language, chosen for the iOS app so it would feel truly native. · area: runtime
- [Kotlin](https://kotlinlang.org/) — The language Codex used for the Android app. · area: runtime
- [Cursor](https://cursor.com/) — AI code editor whose output the founder has a separate agent review. · area: ai-llm
- [Google Workspace](https://workspace.google.com/) — Mail, calendar and docs that the founder's agents are connected to. · area: utilities
- [Linear](https://linear.app/) — Issue tracker connected to the agents. · area: utilities
- [Notion](https://www.notion.so/) — Docs workspace connected to the agents. · area: utilities
- [Pipedrive](https://www.pipedrive.com/) — Sales CRM the agents can use. · area: utilities
- [QuickBooks](https://quickbooks.intuit.com/) — Accounting software the agents can access. · area: utilities

## Worth learning next
- Practice writing coding-agent tasks as user stories with acceptance criteria for your Node.js services.
- Look into connecting agents to internal tools through MCP with scoped, least-privilege access.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-how-this-founder-built-a
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1c10f44ba3c84a)
