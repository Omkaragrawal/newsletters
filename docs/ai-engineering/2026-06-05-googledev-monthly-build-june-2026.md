---
title: "The Monthly Build - Google Developer Program - June 2026"
source: "Google Developer Program"
date: 2026-06-05
topic: ai-engineering
tags: [gemini, antigravity, agents, mcp, google-cloud, api-keys]
link: ""
gmail_thread: "19e9596bc5b42d7f"
---

## Summary

Richard Seroter's June roundup is the post-I/O edition. It leads with Gemini 3.5 Flash, pitched as Google's strongest model for multi-day agentic work, then the Antigravity family growing into a desktop app with dynamic sub-agents, a CLI, the IDE and an SDK, plus Google AI Studio gaining Workspace access and the ability to vibe code and publish Android apps. Chrome DevTools for Agents reaches 1.0 so coding agents can drive a real browser. The fast five cover Android CLI 1.0, Managed Agents in the Gemini API, an official pkg.go.dev API, Agent Platform revisions with traffic splitting and a Skills Registry, and Flutter 3.44 with Dart 3.12. Learning and community picks include an I/O recap, guidance on securing Gemini and Google API keys, configuring MCP servers and skills for Antigravity, and a Gemini Embedding 2 notebook.

## Key takeaways

- Treat Gemini and Google API keys as real secrets: a hijacked key can run up large bills fast, so restrict each key to the APIs and apps that need it, keep keys out of client code, and rotate them.
- Chrome DevTools for Agents 1.0 (MCP server, CLI or agent skills) lets a coding agent load your site, inspect it and debug like a user, which closes the "agent wrote frontend code it never ran" gap and can also flag SEO issues.
- Managed Agents in the Gemini API define an agent (instructions, tools, context) in one command and run it in a Google-hosted sandbox on the Antigravity agent, so you skip building the runtime and isolation yourself.
- Agent Platform now supports agent revisions and traffic splitting, the same canary pattern as Cloud Run services, so a new agent version can take a slice of traffic before full rollout; the Skills Registry centralises agent skills.
- The pkg.go.dev API gives programmatic access to Go module metadata, useful for dependency tooling that today scrapes the site.

## Links

### Builder spotlight

- [Gemini 3.5: frontier intelligence with action](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5/) — Launch post for the Gemini 3.5 family, starting with 3.5 Flash for long-running agentic work, available across the Gemini app, AI Studio, Antigravity and Agent Platform. (not read: fetch limit)
- [Introducing Google Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2/) — The new standalone desktop app with dynamic sub-agents and async task management, alongside the CLI and IDE. (not read: fetch limit)
- [Introducing the Google Antigravity SDK](https://antigravity.google/blog/introducing-google-antigravity-sdk/) — SDK for building your own experiences on the Antigravity coding agent. (not read: fetch limit)
- [An important update: transitioning Gemini CLI to Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) — Google's note on the agent-first terminal tool that replaces Gemini CLI. (not read: fetch limit)
- [Bring any idea to life: Google AI Studio at I/O 2026](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-io-2026/) — AI Studio apps can use Google Workspace resources, a mobile app is coming, and Android apps can be vibe coded and published from AI Studio. (not read: fetch limit)
- [Build full-stack Android apps with Gemini in Google AI Studio](https://developers.googleblog.com/build-full-stack-android-apps-with-gemini-in-google-ai-studio/) — The developer post on building and publishing Android apps from AI Studio. (not read: fetch limit)
- [Streamline your AI coding workflow with Chrome DevTools for agents 1.0](https://developer.chrome.com/blog/devtools-for-agents-v1) — Release post for the MCP server, CLI and agent skills that let agents simulate users, debug and audit pages. (not read: fetch limit)

### Fast five

- [Android CLI now stable 1.0](https://developer.android.com/blog/posts/android-cli-now-stable-1-accelerate-developing-for-android-using-any-agent) — Create projects, query Android docs, manage emulators and deploy from any agent; 1.0 can attach to a running Android Studio. (not read: fetch limit)
- [Introducing Managed Agents in the Gemini API](https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api/) — Define an agent in one command and run it in a Google sandbox powered by the Antigravity agent. (not read: fetch limit)
- [Introducing the pkg.go.dev API](https://go.dev/blog/pkgsite-api) — Official endpoints for querying metadata about published Go modules. (not read: fetch limit)
- [Manage revisions and traffic (Gemini Enterprise Agent Platform)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/manage-revisions-and-traffic) — Docs for agent versioning and splitting traffic between revisions. (not read: fetch limit)
- [Skill Registry overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/skill-registry) — Central place to discover and manage agent skills on Agent Platform. (not read: fetch limit)
- Managed Agents on Agent Platform and Antigravity for Google Cloud customers under enterprise terms are linked only through tracking redirects. (not read: failed)
- [That's a wrap: Everything Flutter at Google I/O 2026](https://blog.flutter.dev/thats-a-wrap-everything-flutter-at-google-i-o-2026-f316e57186e3) — Flutter's I/O recap: Flutter 3.44, the generative UI (A2UI) package update, agent skills for Dart and Flutter, and Dart 3.12; Flutter cites 1.5M monthly users and 1,700 contributors. (not read: fetch limit)

### Level up with learning

- [100 things we announced at Google I/O 2026](https://blog.google/innovation-and-ai/technology/ai/google-io-2026-all-our-announcements/) — The full list behind the I/O recap video. (not read: fetch limit)
- [Securing your Gemini and Google API keys](https://cloud.google.com/blog/topics/developers-practitioners/api-keys-are-open-secrets) — Why API keys behave like open secrets and the steps to limit damage if one leaks. (not read: fetch limit)

### Developer community

- [Configuring MCP servers and skills for Antigravity CLI and IDE](https://dev.to/gde/configuring-mcp-servers-and-skills-for-antigravity-cli-and-ide-2bh0) — Darren's walkthrough of attaching MCP servers and agent skills to the new Antigravity tools. (not read: fetch limit)
- The Gemini Embedding 2 Colab notebook by Pedro and Fabricio is linked only through a tracking redirect. Related: [Gemini Embedding 2: our first natively multimodal embedding model](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2/) — maps text, images and other inputs into one vector space. (not read: failed)

## Packages and tools

- [Gemini 3.5 Flash](https://deepmind.google/models/gemini/) — Google's fast frontier model for long agentic workflows. · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Agent-first coding platform: desktop app, CLI, IDE and SDK. · area: ai-llm
- [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) — Chrome DevTools for coding agents as an MCP server and CLI, now 1.0. · area: testing
- [Android CLI](https://developer.android.com/tools/agents/android-cli) — Command-line Android build, test and device tooling for agents, now 1.0. · area: cli-terminal
- [pkg.go.dev API](https://go.dev/blog/pkgsite-api) — Official API for Go module metadata. · area: build-tooling
- [Flutter](https://github.com/flutter/flutter) — Cross-platform UI framework, now 3.44 with GenUI/A2UI updates and agent skills. · area: frontend-ui

## Worth learning next

- An API-key hygiene pass on your own services: per-key API and referrer restrictions, server-side proxies for client apps, billing alerts.
- Wiring chrome-devtools-mcp into your coding agent so it verifies frontend changes in a real browser.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e9596bc5b42d7f)
