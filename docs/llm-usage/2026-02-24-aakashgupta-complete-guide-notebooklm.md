---
title: "Complete Guide to NotebookLM"
source: "Product Growth (Aakash Gupta)"
date: 2026-02-24
topic: llm-usage
tags: [notebooklm, ai-tools, research-workflow, ai-news, grounding]
link: "https://www.news.aakashg.com/p/complete-guide-to-notebooklm"
gmail_thread: "19c8ceda8b4f77a0"
---

## Summary

The weekly AI Update opens with the news (Gemini 3.1 Pro, Claude Sonnet 4.6 with a 1M context window, Claude Code Security, Figma importing Claude Code UI as editable layers, OpenClaw's creator joining OpenAI) and then gives a long guide to Google's NotebookLM. The guide's case is that NotebookLM answers only from the sources you load, which makes it a traceable research tool, and walks through a research-to-prototype afternoon: Deep Research, mind map, audio overviews, source toggling, then infographics, a slide deck and a Gemini Canvas prototype. It closes with notes from a YC interview with Anthropic's Boris Cherny.

## Key takeaways

- NotebookLM's key design choice is sole-sourced answers: it says when the answer isn't in your sources instead of filling gaps from training data, so every claim traces back to a document.
- Toggle sources on and off before asking (only research papers, then only practitioner guides, then both) to turn a pile of documents into something you can interrogate by slice.
- Note-to-source loop: save a good answer as a note, convert it to a source, then generate outputs from that curated layer.
- NotebookLM has no official API; community MCP servers (`uv tool install notebooklm-mcp-cli`) let coding agents create notebooks, add sources and run research from one prompt.
- From the Cherny interview: build for the model six months out, because scaffolding written around today's model limits becomes technical debt when the next model ships.
- Gemini 3.1 Pro keeps a 1M-token context and raises output to 65K tokens; it ranked #3 for text on Arena behind Opus 4.6 but top for image generation.

## Links

- [Gemini 3.1 Pro: A smarter model for your most complex tasks](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) — Google's launch post for Gemini 3.1 Pro. (not read: fetch limit)
- [Introducing Claude Sonnet 4.6](https://www.anthropic.com/news/claude-sonnet-4-6) — Anthropic's launch of Sonnet 4.6 with a 1M-token context window; the issue sees it as cheap frontier performance for SMB automation. (not read: fetch limit)
- [Claude Code Security](https://www.anthropic.com/news/claude-code-security) — Anthropic's tool that scans codebases for vulnerabilities and proposes patches; the issue says it shook the AppSec market. (not read: fetch limit)
- [OpenClaw creator Peter Steinberger joins OpenAI](https://www.theregister.com/2026/02/16/open_ai_grabs_openclaw) — Coverage of OpenAI hiring the OpenClaw developer to work on personal agents. (not read: fetch limit)
- [NotebookLM](https://notebooklm.google.com/) — Google's source-grounded research notebook. (not read: fetch limit)

## Packages and tools

- [NotebookLM](https://notebooklm.google.com/) — Source-grounded research notebook that generates audio overviews, slides, infographics, mind maps and data tables. · area: ai-llm
- [notebooklm-mcp-cli](https://pypi.org/project/notebooklm-mcp-cli/) — Community MCP server and CLI to drive NotebookLM from coding agents. · area: ai-llm
- [Gemini Canvas](https://gemini.google.com/) — Gemini's workspace for building interactive app prototypes from a notebook. · area: ai-llm
- [v0](https://v0.dev/) — Vercel's quick UI prototyping tool. · area: frontend-ui
- [Magic Patterns](https://www.magicpatterns.com/) — AI UI prototyping tool. · area: frontend-ui
- [Speechify](https://speechify.com/) — Dictation and text-to-speech tool used for drafting. · area: utilities
- [Google Labs Pomelli](https://labs.google/pomelli/) — Generates product photography for marketing. · area: ai-llm

## Worth learning next

- Grounded answering with citations (the same idea behind RAG): how to force a model to answer only from retrieved sources and say "not found".
- Writing or using an MCP server to script a research tool from your coding agent.

## Source

- Issue on the web: https://www.news.aakashg.com/p/complete-guide-to-notebooklm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8ceda8b4f77a0)
