---
title: "Hermes Agent."
source: "AI by Aakash"
date: 2026-05-02
topic: ai-engineering
tags: [ai-agents, agent-memory, background-agents, self-hosted, claude, ai-news]
link: "https://www.aibyaakash.com/p/hermes-agent"
gmail_thread: "19de58d4ab3d33cb"
---

## Summary

Aakash Gupta's deep dive on Hermes, the open-source agent from Nous Research that passed 100K GitHub stars in seven weeks. Unlike chat tools that only act while you are present, Hermes runs in the background on a schedule, reaches you on WhatsApp, Telegram, Slack or Signal, loads a standing `SOUL.md` brief before every task, and saves an improved version of each procedure after each run. He gives setup steps (free NVIDIA NIM or local Ollama models, a phone gateway), three use cases (a Sunday briefing, a health-pattern coach, ComfyUI image generation from your phone) and three honest limits. The news section covers Claude's creative-tool connectors, Gemini file generation, the rewritten OpenAI–Microsoft deal and the Cursor SDK.

## Key takeaways

- The difference that matters is a learning loop: after each scheduled run the agent evaluates what worked and stores a better procedure, so week eight of a recurring task beats week one; fixed scheduled prompts (like ChatGPT Tasks) never improve.
- A short persistent profile file (`SOUL.md`) loaded before every session removes the need to re-explain preferences, a cheap form of long-term memory.
- Ollama defaults to a 4K context while Hermes needs at least 64K; set `OLLAMA_CONTEXT_LENGTH=65536` or it fails silently.
- Background agents need an always-on host: either enable wake-for-network on a laptop or run it on a small VPS, and install the gateway as a service so it survives reboots.
- Pitfalls: the loop can learn the wrong lesson from one enthusiastic reply and there is no "unlearn" (edit the skill file or wipe memory), and personal data goes to whichever model provider you configure, so use a local model for private data.

## Links

### News

- [New connectors for Blender, Adobe, Ableton and other creative tools](https://claude.com/changelog/creative-tool-connectors) — Claude connectors that act inside Blender, Autodesk Fusion, Adobe apps, Ableton, SketchUp, Splice and more. (not read: fetch limit)
- [Anthropic becomes Blender's latest corporate patron](https://www.cgchannel.com/2026/04/ai-developer-anthropic-becomes-blenders-latest-corporate-patron/) — Anthropic's patron-level support for the Blender Development Fund, aimed at the Python API. (not read: fetch limit)
- [Anthropic's patronage of Blender downgraded to one-off donation](https://www.cgchannel.com/2026/05/anthropics-patronage-of-blender-downgraded-to-one-off-donation/) — After community pushback, Blender accepted the money as a one-time donation instead. (not read: fetch limit)
- [Generate files in Gemini](https://blog.google/innovation-and-ai/products/gemini-app/generate-files-in-gemini/) — Gemini can create and download Word, Excel, PDF and slide files straight from chat. (not read: fetch limit)
- [OpenAI and Microsoft rewrite their deal: no more exclusivity, no more AGI clause](https://the-decoder.com/openai-and-microsoft-rewrite-their-deal-no-more-exclusivity-no-more-agi-clause/) — The AGI exit clause is removed while OpenAI keeps paying Microsoft a revenue share. (not read: fetch limit)
- [Cursor TypeScript SDK](https://cursor.com/blog/typescript-sdk) — Cursor's agents can now run inside your own products and pipelines. (not read: fetch limit)
- [xAI debuts Imagine Agent in Grok](https://www.testingcatalog.com/xai-debuts-imagine-agent-in-grok-with-open-canvas-ai-workspace/) — Agent mode on an open canvas that plans, generates and iterates on media from one prompt. (not read: fetch limit)

### Resources

- Two Anthropic engineers on prompting Claude for better output — A short talk on prompting Claude well rather than like a search engine. (not read: failed)
- [Stop hitting Claude Code limits](https://www.productcompass.pm/p/stop-hitting-claude-code-limits) — Pawel Huryn's four setup causes of hitting Claude Code limits, with copy-paste fixes. (not read: fetch limit)

### Deep dive

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Nous Research's open-source background agent with scheduled tasks, a learning loop and messaging gateways. (not read: fetch limit)
- [NVIDIA NIM models](https://build.nvidia.com/models) — Hosted open-weight models with free developer API keys, usable as Hermes' backend. (not read: fetch limit)

## Packages and tools

- [Hermes Agent](https://github.com/NousResearch/hermes-agent) — Open-source scheduled agent with persistent profile, self-improving skills and WhatsApp/Telegram/Slack/Signal gateway · area: ai-llm
- [Ollama](https://ollama.com/) — Run local models; set a 64K context for Hermes · area: ai-llm
- [NVIDIA NIM](https://build.nvidia.com/models) — Free hosted open-weight model endpoints · area: ai-llm
- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) — Node-based local image and video generation, available as a Hermes skill · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Earlier open-source agent many users migrated from after a security audit · area: ai-llm

## Worth learning next

- How to build a "learning loop" for a recurring agent task: log outcomes, store the improved procedure as a versioned skill file, and allow rollback.
- Running a scheduled agent as a systemd service or container on a small VPS, with secrets and allow-lists for who can message it.

## Source

- Issue on the web: https://www.aibyaakash.com/p/hermes-agent
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19de58d4ab3d33cb)
