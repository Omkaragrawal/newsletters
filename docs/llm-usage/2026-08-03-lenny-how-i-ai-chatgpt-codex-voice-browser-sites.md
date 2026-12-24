---
title: "How I AI: ChatGPT Codex Voice + browser + Sites: an expert's AI workflow | Nick Baumann (OpenAI)"
source: "How I AI (Lenny's Podcast Network)"
date: 2026-08-03
topic: llm-usage
tags: [codex, voice-agents, ai-workflows, chatgpt, background-agents]
link: "https://www.lennysnewsletter.com/p/how-i-ai-chatgpt-codex-voice-browser"
gmail_thread: "19fc82cfe490a9db"
---

## Summary

Claire Vo talks with Nick Baumann of OpenAI, who demos how he runs large parts
of his work and life through ChatGPT, Codex and Voice. He shows Codex Voice
operating his computer while he talks, Codex thread-forking for parallel tasks,
always-on "heartbeat" monitors in ChatGPT Work, building and publishing a live
site with ChatGPT Sites, and a plugin that turns dozens of raw clips into
finished videos overnight. The episode argues voice is the easiest way to give
AI rich context and that latency is becoming a key product choice.

## Key takeaways

- Talk instead of typing when giving an agent context ("the yapper's API"): speaking freely produces more context than crafting a precise prompt, and more context usually means better output.
- Run independent tasks as parallel agent threads: Codex Voice, triggered by a hotkey and reading the screen through Appshots, spins up separate threads to book a flight, file an expense and check a calendar at once.
- Codex can fork or branch a thread, or pull context from past conversations, when a task grows complex, so you don't have to organise context up front.
- No-code always-on agents ("heartbeats") can watch for events such as a suspicious card charge, a nearby package or an email needing attention, and notify you.
- ChatGPT Sites behaves like a small deployment platform (SQL database, file storage, environment variables, email-based access control), good enough for internal tools and private resources.
- Once a model has the right tools, response speed can matter more than a further reasoning gain; products built around "waiting is unavoidable" will lose to ones that feel immediate.

## Links

- [Nick Baumann's 3 Advanced ChatGPT Workflows](https://www.chatprd.ai/how-i-ai/nick-baumanns-3-advanced-chatgpt-workflows) — ChatPRD's written walkthrough of the episode's three workflows. (not read: fetch limit)
- [Use ChatGPT Voice as a Personal Assistant for Logistics and Travel](https://www.chatprd.ai/how-i-ai/workflows/use-chatgpt-voice-as-a-personal-assistant-for-logistics-and-travel) — Step-by-step guide to driving travel booking, expenses and calendar checks by voice with parallel Codex threads. (not read: fetch limit)
- [Build and Deploy a Live Website with a Single ChatGPT Prompt](https://www.chatprd.ai/how-i-ai/workflows/build-and-deploy-a-live-website-with-a-single-chatgpt-prompt) — Guide to building and publishing a tips site on ChatGPT Sites with its database, storage and access controls. (not read: fetch limit)
- [Automate UGC Video Editing From Raw Clips with ChatGPT](https://www.chatprd.ai/how-i-ai/workflows/automate-ugc-video-editing-from-raw-clips-with-chatgpt) — Guide to a plugin that transcribes 50-60 clips, picks the best takes from a spoken story outline and assembles vertical videos overnight. (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex/) — OpenAI's coding and computer-use agent; adds Voice control, Appshots screen reading and thread-forking. · area: ai-llm
- [ChatGPT](https://chatgpt.com/) — OpenAI's assistant; Work heartbeats run always-on monitors and Sites hosts small apps with a SQL database, storage and env vars. · area: ai-llm

## Worth learning next

- Splitting a backend task into independent parallel agent threads (and merging results) in your own Codex or Claude Code workflow.
- Event-driven monitor agents: how "heartbeat" style watchers map onto webhooks and queues you already run.
- Measuring and budgeting latency in LLM features, and when to trade reasoning depth for speed.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-i-ai-chatgpt-codex-voice-browser
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fc82cfe490a9db)
