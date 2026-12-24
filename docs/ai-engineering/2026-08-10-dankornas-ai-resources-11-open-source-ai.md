---
title: "AI Resources of the Week #11: open-source AI, agent workflows, and builder tools"
source: "Dan's AI Notes"
date: 2026-08-10
topic: ai-engineering
tags: [open-source, agent-workflows, claude-code, ai-tools, low-code]
link: "https://dankornas.substack.com/p/ai-resources-of-the-week-11-open"
gmail_thread: "19feb66777c3eed2"
---

## Summary

A weekly shortlist of five open-source repos for AI builders plus a book pick. This issue covers a curated directory of open-source AI projects, a desktop app that turns 2D video into stereo 3D with depth models, a workspace kit for agents in Google Antigravity, a monitor for several Claude Code sessions at once, and Frappe's low-code website builder. The book pick is Hugging Face in Action.

## Key takeaways

- Agent workspaces are becoming a "contract" of files: AG Kit drops rules, skills, specialist agents, workflows, memory and a PreToolUse safety hook into an `.agents/` folder, so a project's agent setup is versioned like code.
- A pre-tool-use command gate is a cheap guardrail: block or ask before destructive shell commands instead of trusting the agent.
- Running several coding-agent sessions in parallel needs a status view; Claude Code hooks plus file-based state are enough to show which session is running, waiting or done, with no API server.
- Curated lists that admit projects on maintenance and documentation rather than star counts are a better starting map than raw GitHub search.

## Links

- [alvinreal/awesome-opensource-ai](https://github.com/alvinreal/awesome-opensource-ai) — A daily-refreshed curated list of open-source AI models, tools and infrastructure, tagged across agents, LLMs, RAG, ML and MLOps.
- [VisionDepth/VisionDepth3D](https://github.com/VisionDepth/VisionDepth3D) — A desktop app that converts 2D images and video to stereo 3D (SBS, VR180, anaglyph) using AI depth estimation, with frame interpolation and upscaling on CUDA or DirectML via PyTorch, ONNX Runtime and Diffusers.
- [vudovn/ag-kit](https://github.com/vudovn/ag-kit) — An open-source toolkit for Google Antigravity agents: rules, skills, specialist agents, workflows, persistent memory, MCP guidance and a safety hook for risky shell commands; installed with `npx @vudovn/ag-kit init`.
- [onikan27/claude-code-monitor](https://github.com/onikan27/claude-code-monitor) — A macOS-only, MIT tool to watch many Claude Code sessions live from a terminal UI or a phone web page, with focus switching for iTerm2, Terminal.app and Ghostty.
- [frappe/builder](https://github.com/frappe/builder) — A low-code website builder with a Figma-like editor, AI page help and one-click publishing, built on the Frappe Framework with a Vue-based Frappe UI frontend.
- [Hugging Face in Action](https://www.manning.com/books/hugging-face-in-action) — Wei-Meng Lee's Manning book on building end-to-end AI apps with Hugging Face: Transformers pipelines, vision, datasets, AutoTrain, agents, LangChain, LlamaIndex, Gradio and local LLMs.

## Packages and tools

- [awesome-opensource-ai](https://github.com/alvinreal/awesome-opensource-ai) — Curated directory of open-source AI projects · area: ai-llm
- [VisionDepth3D](https://github.com/VisionDepth/VisionDepth3D) — Desktop 2D-to-3D video converter using AI depth models · area: ai-llm
- [@vudovn/ag-kit](https://www.npmjs.com/package/@vudovn/ag-kit) — Agent workspace kit (rules, skills, workflows, safety hook) for Google Antigravity · area: ai-llm
- [claude-code-monitor](https://www.npmjs.com/package/claude-code-monitor) — Terminal and mobile monitor for multiple Claude Code sessions (macOS) · area: cli-terminal
- [Frappe Builder](https://github.com/frappe/builder) — Low-code visual website builder on the Frappe Framework · area: frontend-ui
- [FFmpeg](https://ffmpeg.org) — Media encoding pipeline used by VisionDepth3D for rendered output · area: utilities
- [Gradio](https://github.com/gradio-app/gradio) — Python library for quick ML demo UIs, covered in the book pick · area: ai-llm

## Worth learning next

- Claude Code hooks (PreToolUse and others) for guardrails and status reporting in your own agent workflows.
- Structuring an `.agents/` or `AGENTS.md` workspace so agent rules and skills live in the repo.

## Source

- Issue on the web: https://dankornas.substack.com/p/ai-resources-of-the-week-11-open
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19feb66777c3eed2)
