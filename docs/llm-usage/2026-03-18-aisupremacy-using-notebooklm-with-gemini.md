---
title: "Using NotebookLM with Gemini"
source: "AI Supremacy"
date: 2026-03-18
topic: llm-usage
tags: [notebooklm, gemini, grounding, embeddings, ai-tools, learning]
link: "https://www.ai-supremacy.com/p/using-notebooklm-with-gemini-2026"
gmail_thread: "19d00a19d2d9537c"
---

## Summary

A Google AI roundup followed by a beginner guide from Jeff Morhous (The AI-Augmented Engineer). The roundup covers NotebookLM's Cinematic Video Overviews, the Gemini-powered "Ask Maps" and Immersive Navigation in Google Maps, Gemini Embedding 2 (Google's first multimodal embedding model), Google Personal Intelligence, and Similarweb traffic data showing Gemini gaining share on ChatGPT. The guide walks through building a notebook from your own notes or from NotebookLM's Fast or Deep Research, then using audio overviews, slide decks, quizzes and mind maps, and finally attaching a notebook to a Gemini chat. Its rule of thumb: use NotebookLM to learn material, use Gemini with a notebook attached when you create something from it.

## Key takeaways

- NotebookLM answers are grounded in the sources you load, which cuts hallucinations; on its own it mostly refuses questions outside those sources, while Gemini with a notebook attached mixes your sources with world knowledge and web search.
- Split the jobs: NotebookLM for taking information in (audio overviews, quizzes for active recall, mind maps), Gemini plus an attached notebook for producing new work from it.
- Gemini Embedding 2 maps text (up to 8,192 tokens), up to 6 images, up to 120 s of video, native audio and PDFs up to 6 pages into one vector space, useful for multimodal search and RAG without transcribing first.
- Sources can be added by upload, URL or pasted text (for example Markdown copied from Obsidian), or found by NotebookLM's Fast Research (quick web crawl) or Deep Research (slower, deeper).
- Similarweb data in the issue shows NotebookLM passing Perplexity in site visits in early 2026 and more ChatGPT users also using Gemini.

## Links

### Google AI updates

- [Generate your own Cinematic Video Overviews in NotebookLM](https://blog.google/innovation-and-ai/products/notebooklm/generate-your-own-cinematic-video-overviews-in-notebooklm/) — NotebookLM uses Gemini 3, Nano Banana Pro and Veo 3 to turn notes into animated videos, for Google AI Ultra subscribers, capped at 20 a day. (not read: fetch limit)
- [How we're reimagining Maps with Gemini](https://blog.google/products-and-platforms/products/maps/ask-maps-immersive-navigation/) — Ask Maps for conversational questions about places and routes, plus Immersive Navigation with a 3D route view, lane and sign detail, see-through buildings, plain-language route trade-offs and arrival guidance. (not read: fetch limit)
- [Gemini Embedding 2: Our first natively multimodal embedding model](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2/) — One embedding space for text, images, video, audio and PDFs, with the input limits listed above. (not read: fetch limit)
- [Building with Gemini Embedding 2: agentic multimodal RAG and beyond](https://developers.googleblog.com/building-with-gemini-embedding-2/) — Google's developer post on using the model for multimodal retrieval. Not linked in the issue; added as the developer reference. (not read: fetch limit)

The issue also links a batch of NotebookLM guides by other newsletters (hidden features, prompt lists, a ChatGPT vs Claude vs Gemini blind test, the Google Workspace CLI with Claude Code, NotebookLM plus Obsidian research stacks, and Jeff Morhous's own posts on learning with NotebookLM, Claude Code tips and vibe coding). Their links are tracking redirects that could not be resolved in this run.

## Packages and tools

- [NotebookLM](https://notebooklm.google.com/) — Google's source-grounded research and learning notebook (audio overviews, quizzes, mind maps, slide decks) · area: ai-llm
- [Gemini Embedding 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2/) — Multimodal embedding model for search and RAG · area: ai-llm
- [Obsidian](https://obsidian.md/) — Markdown notes app used as the source of study notes · area: utilities

## Worth learning next

- Try a multimodal embedding model on PDFs plus images in a small RAG prototype and compare it with text-only chunking.
- Build a study notebook for one backend topic (for example Kafka internals) and use the quiz feature for active recall.

## Source

- Issue on the web: https://www.ai-supremacy.com/p/using-notebooklm-with-gemini-2026
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d00a19d2d9537c)
