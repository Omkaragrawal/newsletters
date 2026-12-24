---
title: "MiniMax Agent: Clawdbot, Cowork, and Skills In One App"
source: "Daily Dose of Data Science"
date: 2026-02-04
topic: llm-usage
tags: [ai-agents, agent-skills, multi-agent, diagrams, checkpointing]
link: "https://blog.dailydoseofds.com/p/minimax-agent-clawdbot-cowork-and"
gmail_thread: "19c253ed0ab1e489"
---

## Summary

A short two-part issue. The first part presents MiniMax Agent as a desktop agent that combines what Clawdbot (a self-hosted assistant living in chat apps), Claude Cowork (Anthropic's folder-based desktop agent) and Agent Skills (on-demand instruction sets) each do: research with search, browser use and MCPs, building full-stack apps, GitHub, Figma and Slack connectors, multimodal input, and checkpoint restore to roll back and re-run from any step. The second part explains Google's PaperBanana, a five-agent pipeline that turns a paper's methodology text into a publication-quality diagram.

## Key takeaways

- PaperBanana splits the job across agents: a Retriever picks reference diagrams by visual structure, a Planner turns method text into a visual description, a Stylist applies palette, type and layout rules learned from top papers, and a Visualizer plus Critic loop refines the image for three rounds.
- Surprising finding: randomly chosen example diagrams work nearly as well as topic-matched ones; showing the model what good output looks like matters more than relevance of the example.
- Humans preferred PaperBanana's figures about three times out of four in blind comparisons; statistical plots are generated as code for numeric precision.
- Checkpoint and restore (roll back to any step and re-run) is a useful feature to look for in any long-running agent tool.

## Links

- [MiniMax Agent](http://agent.minimax.io) — MiniMax's AI assistant platform, pitched on its site as tools for programming, documents, podcasts and more; the issue tested it by turning a paper into a slide deck.
- [PaperBanana: Automating Academic Illustration for AI Scientists](https://arxiv.org/abs/2601.23265) — The paper: an agentic system of retrieval, planning, styling, rendering and self-critique agents that beats baselines on accuracy, brevity, clarity and looks on a benchmark of 292 NeurIPS 2025 method diagrams, and also handles statistical plots.

## Packages and tools

- [MiniMax Agent](http://agent.minimax.io) — Desktop AI agent with MCPs, connectors and checkpoint restore. · area: ai-llm
- [OpenClaw (formerly Clawdbot)](https://github.com/openclaw/openclaw) — Open source, self-hosted assistant for WhatsApp, Telegram, Slack and Discord with memory, browser control and terminal access. · area: ai-llm
- [paperbanana](https://pypi.org/project/paperbanana/) — Python package for the PaperBanana illustration pipeline. · area: ai-llm

## Worth learning next

- Retriever, planner and critic loops as a reusable multi-agent pattern for generation tasks.
- How few-shot examples steer output quality, and when relevance of examples matters.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/minimax-agent-clawdbot-cowork-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c253ed0ab1e489)
