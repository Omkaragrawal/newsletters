---
title: "The Monthly Build - Google Developer Program - July 2026"
source: "Google Developer Program"
date: 2026-07-03
topic: ai-engineering
tags: [gemini, gemma, coding-agents, antigravity, google-cloud, agent-security]
link: ""
gmail_thread: "19f2464f0fe9f16a"
---

## Summary

Google's July developer roundup, written by Richard Seroter. The spotlight covers the Android 17 release, Gemini models becoming callable through Apple's Foundation Models framework (via the Firebase Apple SDK) plus Gemini inside Xcode, a new Colab CLI that agents can drive, and Gemma 4 12B, an encoder-free multimodal model that runs on a 16 GB GPU. The "Fast five" adds third-party tools for Chrome DevTools for agents, Antigravity desktop and CLI updates, Lightning Engine for managed Spark going GA, Angular v22, and the experimental DiffusionGemma. Learning links include an AI agents explainer, a codelab on securing agentic coding, and an Agent Development Kit walkthrough.

## Key takeaways

- The "every tool gets a CLI plus an agent skill" pattern continues: the Colab CLI provisions runtimes, runs code and jobs and fetches artifacts, and ships a packaged skill so coding agents use it correctly.
- Gemma 4 12B drops separate vision and audio encoders and processes images and audio natively, while still fitting on a machine with 16 GB of VRAM for local multi-step and agentic work.
- DiffusionGemma generates blocks of text at once instead of token by token, for about 4x faster generation in latency-sensitive local workflows (experimental).
- Lightning Engine for Managed Service for Apache Spark claims up to 4.9x faster jobs than standard Spark and 2x the price-performance of commercial alternatives, with no pipeline changes.
- Chrome DevTools for agents now lets any library expose its own tools to coding agents, so agents can inspect framework-level runtime state, not just the DOM.
- Angular v22 makes Signal Forms, Angular Aria and the asynchronous reactivity APIs production-ready, and adds tooling for agentic coding.
- Shift security left in agentic coding: set security standards and guardrails up front and enforce them during agent sessions (the secure agentic coding codelab pairs this with TDD).

## Links

### Builder spotlight

- [Android 17](https://android-developers.googleblog.com/2026/06/Android-17.html) — The release post; source is in AOSP and developers should update SDKs, libraries, tools and game engines. (not read: fetch limit)
- Android 17 launch video and Android developer productivity update — Companion video and post on new tooling. (not read: failed)
- [Bringing the latest Gemini models to Apple developers](https://blog.google/innovation-and-ai/technology/developers-tools/bringing-gemini-models-to-apple-developers/) — Gemini models callable from Apple's Foundation Models framework, and Gemini integrated into Xcode for multi-step tasks. (not read: fetch limit)
- [Access the Gemini API through Apple's Foundation Models framework](https://firebase.google.com/docs/ai-logic/apple-foundation-models-framework/get-started) — Firebase AI Logic guide for wiring the Firebase Apple SDK into Foundation Models. (not read: fetch limit)
- [Introducing the Google Colab CLI](https://developers.googleblog.com/introducing-the-google-colab-cli/) — Terminal and agent access to Colab runtimes, jobs and artifacts, with a bundled Colab skill. (not read: fetch limit)
- [Introducing Gemma 4 12B](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) — The encoder-free multimodal 12B model with native audio and image input that runs on a laptop. (not read: fetch limit)

### Fast five

- [Third-party developer tools for Chrome DevTools for agents](https://developer.chrome.com/blog/devtools-for-agents-3p-tools) — Libraries can now expose runtime tools that Chrome DevTools for agents makes available to coding agents. (not read: fetch limit)
- Google Antigravity desktop and CLI updates — Better quota screen, side questions mid-conversation, PDF attachments, and frequent CLI improvements. (not read: failed)
- [Lightning Engine for Apache Spark performance deep dive](https://cloud.google.com/blog/products/data-analytics/lighting-engine-for-apache-spark-performance-deep-dive) — How the now-GA engine speeds up Spark on Google Cloud without pipeline changes. (not read: fetch limit)
- [Announcing Angular v22](https://angular.dev/events/v22) — Release overview: Signal Forms, Angular Aria, async reactivity APIs and agentic coding tools. (not read: fetch limit)
- [DiffusionGemma: 4x faster text generation](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/) — Experimental diffusion-based Gemma model that generates whole blocks of text in parallel. (not read: fetch limit)
- [DiffusionGemma model page](https://deepmind.google/models/gemma/diffusiongemma/) — DeepMind's page and developer guide for the model. (not read: fetch limit)

### Level up with learning

- AI agents explained (video) — An introductory explainer for developers new to agents. (not read: failed)
- [Vibecode and Secure an AI Agent Lifecycle with Antigravity and TDD](https://codelabs.developers.google.com/secure-agentic-coding) — Codelab on building an agent, setting security standards and enforcing guardrails throughout agentic coding. (not read: fetch limit)

### Developer community

- Five Android changes every developer should act on — Community article on the Android 17 changes that matter most. (not read: failed)
- Get started with the Agent Development Kit — Community walkthrough building a "fact-checker" agent with ADK. (not read: failed)

## Packages and tools

- [Google Colab CLI](https://github.com/googlecolab/google-colab-cli) — CLI to provision Colab runtimes, run code and jobs and retrieve artifacts, with an agent skill · area: cli-terminal
- [Gemma 4 12B](https://huggingface.co/google/gemma-4-12B-it) — Encoder-free multimodal open model that runs on 16 GB of VRAM · area: ai-llm
- [DiffusionGemma](https://deepmind.google/models/gemma/diffusiongemma/) — Experimental diffusion text model, about 4x faster generation · area: ai-llm
- [Chrome DevTools for agents](https://developer.chrome.com/blog/devtools-for-agents-v1) — MCP server and CLI giving coding agents DevTools access; now extensible by third-party tools · area: build-tooling
- [Google Antigravity](https://antigravity.google/) — Google's agentic coding desktop app and CLI · area: ai-llm
- [Lightning Engine](https://cloud.google.com/products/lightning-engine) — Accelerated engine for Google's managed Apache Spark, now GA · area: devops-infra
- [Angular](https://www.npmjs.com/package/@angular/core) — Web framework; v22 stabilises Signal Forms and async reactivity · area: frontend-ui
- [Firebase Apple SDK](https://github.com/firebase/firebase-ios-sdk) — Firebase SDK that lets Apple apps call Gemini through Foundation Models · area: ai-llm
- [Agent Development Kit](https://github.com/google/adk-python) — Google's framework for building agents · area: ai-llm

## Worth learning next

- Wrapping your own backend tools as a CLI plus agent skill so coding agents can operate them safely.
- Running a small open multimodal model locally (Gemma 4 12B) for private prototyping versus calling hosted APIs.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f2464f0fe9f16a)
