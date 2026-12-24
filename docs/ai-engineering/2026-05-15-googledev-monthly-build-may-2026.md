---
title: "The Monthly Build - Google Developer Program - May 2026"
source: "Google Developer Program"
date: 2026-05-15
topic: ai-engineering
tags: [gemma, gemini, agents, cloud-run, firestore, google-cloud]
link: ""
gmail_thread: "19e29585542bd705"
---

## Summary

Richard Seroter's May roundup centres on Google's agent stack after Cloud Next '26. It leads with Gemma 4 (Apache 2.0 open models from edge size to 31B), Gemini 3.1 Flash TTS with inline audio tags, the Agents CLI that hands coding agents the skills to scaffold, evaluate and deploy agents, and the new Gemini Enterprise Agent Platform for the whole agent lifecycle. The fast five cover Google Play's Q1 recap, Android Studio Panda 4, Cloud Run's agent-focused features (instances, SSH, sandboxes), new Maps grounding tools for agents and Firestore pipeline operations going GA. Community picks are a fully local agent on Gemma 4 with Docker Model Runner and ADK, and why the Flutter site was rebuilt in Dart with Jaspr.

## Key takeaways

- Firestore (enterprise edition) pipeline operations are now GA and add full-text search with relevance scoring, geospatial distance sorting, subqueries that act as joins across collections, and DML stages for bulk update and delete; search and geo are still preview, and inserts and transactions are not there yet.
- Gemma 4 ships in four sizes (E2B and E4B for devices, a 26B mixture-of-experts that activates about 3.8B parameters per token, and a 31B dense model) under Apache 2.0, with function calling, JSON output and 128K to 256K context, so it is a realistic self-hosted option for agent tool calls.
- Cloud Run is turning into an agent host: single long-running instances (`gcloud run instances create`) with Cloud Storage mounts, SSH into running containers, built-in isolated sandboxes for agent code execution (coming), and RTX PRO 6000 GPUs that still scale to zero.
- Agents CLI injects agent-building skills into Claude Code, Cursor or Gemini CLI with one `uvx` command, runs local evals (`eval run`, `eval compare`) and automates CI/CD and deployment to Agent Runtime, Cloud Run or GKE.
- Gemini Enterprise Agent Platform (the successor to Vertex AI for agents) splits into build (ADK, Agent Studio), run (Agent Runtime, Memory Bank, Sessions), govern (Agent Identity, Registry, Gateway) and improve (simulation, evaluation, observability), a useful checklist for any in-house agent platform.

## Links

### Builder spotlight

- [Gemma 4: Byte for byte, the most capable open models](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Launch post: four sizes from E2B to a 31B dense model, Apache 2.0, reasoning, function calling, structured JSON, image and video input, up to 256K context; the 31B ranks third among open models on the Arena text board.
- [Gemini 3.1 Flash TTS: the next generation of expressive AI speech](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-tts) — A text-to-speech model with native multi-speaker dialogue, 70+ languages and audio tags that steer style, pace and delivery; in preview in the Gemini API, AI Studio and Vertex AI.
- A Flash TTS prompting guide and an in-person Gemma 4 events page are linked only through tracking redirects. (not read: failed)
- [Agents CLI in Agent Platform: create to production in one CLI](https://developers.googleblog.com/en/agents-cli-in-agent-platform-create-to-production-in-one-cli/) — Gives coding assistants skills for the Google agent stack, local eval commands, and automated provisioning, CI/CD and deployment with registration in Gemini Enterprise. The issue links a talk on it by Pier Paolo Ippolito and Ivan Cheung through a redirect.
- [Introducing Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform) — Lays out the platform's build, run, govern and optimise layers, from ADK and Agent Studio to Agent Gateway and Agent Optimizer.
- Highlights from The Android Show: Developers Cut (AppFunctions, UI automation and Android's new intelligence system) is linked only through a tracking redirect. (not read: failed)

### Fast five

- The Latest from Google Play: Q1 2026 report is linked only through a tracking redirect. (not read: failed)
- [Level up your development with Planning Mode and Next Edit Prediction in Android Studio Panda 4](https://developer.android.com/blog/posts/level-up-your-development-with-planning-mode-and-next-edit-prediction-in-android-studio-panda-4/) — Panda 4 is stable with a planning mode that reasons through multi-stage tasks first and edit prediction that anticipates changes across several files. (not read: fetch limit)
- [What's new in Cloud Run at Next '26](https://cloud.google.com/blog/products/serverless/whats-new-for-cloud-run-at-next26) — Single instances with storage mounts for long-running agents, SSH into containers, built-in agent sandboxes and service bindings (coming), Blackwell GPUs that scale to zero; Cloud Run developer and app counts doubled last year.
- [Powering the next era of agentic experiences: new grounding capabilities](https://mapsplatform.google.com/resources/blog/powering-the-next-era-of-agentic-experiences-announcing-new-grounding-capabilities/) — Maps Grounding Lite exposes 300M+ places, weather and routing to LLMs over MCP; the Agentic UI Toolkit turns agent answers into maps and place cards; Imagery Grounding (private preview) ties generated images to real Street View locations.
- [Firestore levels up: Bringing the power of search and JOINs to NoSQL](https://firebase.blog/posts/2026/04/firestore-pipelines-ga/) — Pipeline operations GA on enterprise edition with full-text search, geo sorting, subquery joins and update/delete DML; inserts and transactions are planned.

### Level up with learning

- Google I/O 2026 livestream schedule (May 19 to 20) and the Google and Kaggle AI agents vibe-coding course are event and course links. (not read: failed)

### Developer community

- Mazlum's post on running an agent fully locally with Gemma 4, Docker Model Runner and ADK is linked only through a tracking redirect. Related: [Gemma 4 is Here: Now Available on Docker Hub](https://www.docker.com/blog/gemma4-dockerhub/) — `docker model pull gemma4` fetches the E2B, E4B, 26B A4B and 31B variants, with Model Runner support rolling out.
- [Jaspr: Why web development in Dart might just be a good idea](https://opensource.googleblog.com/2026/04/jaspr-why-web-development-in-dart-might-just-be-a-good-idea.html) — Jaspr's creator Kilian Schulte on writing websites in Dart with a component model that feels like Flutter but renders real HTML. (not read: fetch limit)
- [We rebuilt Flutter's websites with Dart and Jaspr](https://flutter.dev/blog/we-rebuilt-flutters-websites-with-dart-and-jaspr) — The Flutter team's account of moving its sites onto Dart and Jaspr. (not read: fetch limit)

## Packages and tools

- [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/) — Google's Apache 2.0 open model family, E2B to 31B, with tool calling and long context. · area: ai-llm
- [Agents CLI](https://github.com/google/agents-cli) — CLI that gives coding agents skills to scaffold, evaluate and deploy ADK agents on Google Cloud. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's agent framework used across the platform and local examples. · area: ai-llm
- [Docker Model Runner](https://docs.docker.com/ai/model-runner/) — Runs LLMs such as Gemma 4 locally through Docker. · area: devops-infra
- [Maps Grounding Lite](https://developers.google.com/maps/ai/grounding-lite) — MCP server exposing Google Maps places, weather and routes to agents. · area: ai-llm
- [Jaspr](https://github.com/schultek/jaspr) — Dart web framework for building websites with Flutter-like components. · area: frontend-ui
- [Android Studio Panda 4](https://developer.android.com/studio) — Stable release with Planning Mode and Next Edit Prediction. · area: build-tooling

## Worth learning next

- Firestore pipeline joins and search versus a separate search index: when a document DB's built-in search is enough.
- Self-hosting an open model such as Gemma 4 for agent tool calls, and the cost and latency trade-off against hosted APIs.
- Sandboxing agent-generated code execution (Cloud Run sandboxes, containers) in a Node.js backend.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e29585542bd705)
