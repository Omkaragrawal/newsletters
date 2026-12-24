---
title: "The Monthly Build - Google Developer Program - April 2026"
source: "Google Developer Program"
date: 2026-04-03
topic: ai-engineering
tags: [gemini, mcp, cloud-run, ai-coding, google-cloud, agent-security]
link: ""
gmail_thread: "19d5179fdf4b6e06"
---

## Summary

Richard Seroter's April roundup leads with Google AI Studio's move to full-stack "vibe coding" (production database and auth options, a stronger coding agent, long build sessions), which largely replaces the Firebase Studio experiment. It also covers Gemini 3.1 Flash-Lite as the cheap, fast Gemini 3 model, Google's dozen-plus managed MCP servers plus a new open Colab MCP server, and a video on securing ADK agents with Model Armor. The fast five: Matter device setup guides, one-click IAP for Cloud Run, the Android Bench LLM leaderboard, Firebase A/B testing on the web and an upgraded Stitch design tool.

## Key takeaways

- Cloud Run now integrates Identity-Aware Proxy directly: one click in the console or `gcloud run deploy SERVICE --iap`, with no load balancer to set up and no load balancer cost, which makes internal tools behind Google sign-in trivial.
- Android Bench grades models on real Android issues taken from public GitHub repos (breaking API changes, Wear networking, Compose migrations), verified by unit or instrumentation tests; first-release models solved 16 to 72% of tasks, with Gemini 3.1 Pro first and Claude Opus 4.6 close behind.
- Google runs managed MCP servers for Maps, BigQuery, Firestore, Vertex AI and Cloud Run, and an open-source Colab MCP server that lets an agent use notebooks (and their compute) as a tool.
- Gemini 3.1 Flash-Lite is the pick for high-volume, cost-sensitive calls that still need reasoning and multimodal input.
- Model Armor plus ADK and Antigravity is Google's answer for guarding custom agents against data leakage and prompt attacks.

## Links

### Builder spotlight

- Google AI Studio full-stack vibe-coding launch post and the note on Firebase Studio's future are linked only through tracking redirects. (not read: fetch limit)
- [Gemini 3.1 Flash-Lite: Built for intelligence at scale](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-lite/) — Google's launch of its fastest, cheapest Gemini 3 series model for high-volume workloads, in AI Studio and Vertex AI. (not read: fetch limit)
- [Announcing the Colab MCP Server: Connect Any AI Agent to Google Colab](https://developers.googleblog.com/announcing-the-colab-mcp-server-connect-any-ai-agent-to-google-colab/) — An open MCP server that lets any agent create and run Colab notebooks as a tool. (not read: fetch limit)
- Google's managed MCP servers for Maps and Cloud services, and Aron Eidelman's video on protecting agents with Model Armor, ADK and Antigravity, are linked only through tracking redirects. (not read: fetch limit)

### Fast five

- Matter device setup and reset instructions in the Google Home Developer Console (a 10% lift in commissioning success) is linked only through a tracking redirect. (not read: fetch limit)
- [IAP integration with Cloud Run](https://cloud.google.com/blog/products/serverless/iap-integration-with-cloud-run) — Announces GA of direct IAP on Cloud Run (console click or `--iap` flag) and an "Allow public access" option that skips the invoker IAM check, removing the need for a load balancer.
- [Elevating AI-assisted Android development and improving LLMs with Android Bench](https://developer.android.com/blog/posts/elevating-ai-assisted-android-development-and-improving-ll-ms-with-android-bench) — Introduces a leaderboard of models on real Android repo issues checked by tests, without tool use in v1; models completed 16 to 72% of tasks.
- Firebase A/B testing for web apps and the Stitch infinite-canvas update are linked only through tracking redirects. (not read: fetch limit)

### Learning and community

- A codelab on going from Stitch designs to code in Antigravity via the Stitch MCP server, a developer's guide to agent protocols (MCP, A2A, AP2 and others with code samples), an Angular community roundup and a post on querying images and videos in BigQuery with BigLake object tables are linked only through tracking redirects. (not read: fetch limit)

## Packages and tools

- [Colab MCP server](https://github.com/googlecolab/colab-mcp) — Open-source MCP server exposing Google Colab notebooks to agents. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's agent framework, paired with Model Armor for agent safety. · area: ai-llm

## Worth learning next

- Putting internal admin tools on Cloud Run behind IAP instead of rolling your own auth.
- Which managed MCP servers (BigQuery, Firestore) could replace custom tool code in your agents.
- Prompt-injection and data-leak guards (Model Armor or similar) in front of agent tools.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d5179fdf4b6e06)
