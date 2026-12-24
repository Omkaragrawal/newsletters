---
title: "The Complete Guide to Perplexity Computer"
source: "AI by Aakash"
date: 2026-03-28
topic: llm-usage
tags: [ai-agents, agent-orchestration, agent-costs, prompting, openclaw, ai-news]
link: "https://www.aibyaakash.com/p/perplexity-computer-guide"
gmail_thread: "19d30f0b0e35be70"
---

## Summary

Aakash Gupta's weekly AI roundup leads with OpenAI shutting down Sora and its video generation entirely to focus on chat, code and enterprise, then covers the LiteLLM supply-chain attack, Apple's agent features in Xcode, and Google's TurboQuant KV-cache compression. The main piece is a hands-on guide to Perplexity Computer, a cloud agent system where an orchestrator splits a prompt into sub-agents on about 19 models, each running in a Firecracker microVM with 400+ connectors and scheduled tasks. Most of the guide is about controlling credit spend: vague prompts spawn many sub-agents, so the author offers a checklist for scoping prompts and eight workflow examples with full prompts.

## Key takeaways

- In an orchestrator-plus-sub-agents system, cost scales with how many interpretations a prompt allows: every unexcluded topic, output type (images, video, code) or uncapped source list becomes another billed sub-agent.
- The author's prompt checklist (AGENT): one deliverable, explicit guardrails (scope, output types to suppress, source caps), optional model hints, a "propose a plan and wait for my confirmation" checkpoint, and a target format with a length cap and delivery target.
- Watch for retry loops on failed connectors (they silently burn credits), run a small calibration version of a task before scaling it, and use the cheapest tier (search, deep research) when it can answer.
- Every task runs in an isolated Firecracker microVM with no local file access, the safety argument versus local agents like OpenClaw; custom MCP server URLs extend it to private APIs.
- Structural risk: the product is a routing layer over other labs' models (Claude for orchestration, Gemini for research, Grok for quick tasks), which model vendors can bundle themselves.
- Supply-chain warning from the news section: a poisoned LiteLLM release (about 97M monthly downloads) exfiltrated SSH keys, cloud tokens and .env files on install; agent stacks inherit their dependencies' risk.

## Links

### This week's news

- [OpenAI exits video generation (Sora announcement)](https://x.com/soraofficialapp/status/2036546752535470382) — Sora's account confirming the app and API are winding down; the author ties it to Sora's tiny consumer revenue and GPU cost against a focus on coding and enterprise. (not read: failed)
- [Anthropic shipped four features in 30 days covering OpenClaw's capabilities](https://x.com/aakashgupta/status/2036233878701298100) — Dispatch, Claude Code Channels, computer use in Cowork and a curated plugin marketplace as an enterprise-safe take on OpenClaw. (not read: failed)
- [The LiteLLM malware was badly vibe coded](https://x.com/aakashgupta/status/2036653323978420322) — The poisoned LiteLLM package was caught only because the malware crashed machines before finishing. (not read: failed)
- [Apple blocked Replit and Vibecode updates](https://x.com/aakashgupta/status/2034857069665230933) — Apple added coding agents to Xcode 26.3 while blocking vibe-coding app updates, framed as a fight over who owns the on-ramp. (not read: failed)
- [TurboQuant: redefining AI efficiency with extreme compression](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/) — Google Research's vector quantizer rotates vectors, applies a standard quantizer and uses one residual bit to correct error, claiming no accuracy loss, at least 6x smaller KV cache, training-free 3-bit cache quantization and up to 8x faster attention on H100s.
- [TurboQuant 8x speedup thread](https://x.com/GoogleResearch/status/2036533564158910740) — Google Research's announcement of the H100 results. (not read: failed)
- [Google's TurboQuant and the Pied Piper comparison](https://techcrunch.com/2026/03/25/google-turboquant-ai-memory-compression-silicon-valley-pied-piper/) — TechCrunch notes the 6x working-memory cut is still a lab result and only targets inference memory, so it won't fix the AI-driven RAM shortage alone.

### Resources and tools

- [Claude Code cloud scheduling](https://x.com/aakashgupta/status/2035176070211617230) — Scheduled Claude Code runs on Anthropic's infrastructure (repo, prompt, cadence) for nightly audits and PR reviews with the laptop off. (not read: failed)
- [Claude opens your apps for you (MCP Apps on mobile)](https://x.com/aakashgupta/status/2036871687321559267) — MCP Apps such as Figma, Canva and Amplitude now run inside Claude on phones. (not read: failed)
- [Dispatch for Cowork sessions](https://x.com/aakashgupta/status/2036189486175101055) — Launch several Cowork tasks from a phone that run independently on the desktop. (not read: failed)
- [I open-sourced my Claude Code setup](https://www.aibyaakash.com/p/i-open-sourced-claude-code-setup) — The author's earlier post on his Claude Code configuration and skills. (not read: fetch limit)
- [You should be using Claude Cowork](https://www.news.aakashg.com/p/you-should-be-using-claude-cowork-465) — The author's earlier guide to Claude Cowork. (not read: fetch limit)
- [Nano Banana 2 ultimate guide](https://www.aibyaakash.com/p/nano-banana-2-ultimate-guide) — The author's guide to Google's image model, used by Computer for images. (not read: fetch limit)

### The guide

- [Perplexity Computer](https://www.perplexity.ai/computer) — Product page for the cloud agent system; the fetched copy only showed Perplexity's generic answer-engine description. (not read: failed)
- [Perplexity's business-model shift](https://x.com/aakashgupta/status/2026755762798887419) — Thread on moving from flat $20 search subscriptions to metered, credit-based agent compute. (not read: failed)
- [Computer replaced $225K/year in marketing tools](https://x.com/aakashgupta/status/2031225401297834363) — The author's thread arguing most MarTech stacks are underused and replaceable by agent workflows. (not read: failed)
- [Structural risk thread](https://x.com/aakashgupta/status/2032333579976655138) — Why a routing layer over other vendors' models is fragile. (not read: failed)
- [Don't sleep on it](https://x.com/aakashgupta/status/2029609831812977067) — Thread calling Computer "OpenClaw for non-technical folks" and noting Perplexity's growth on Ramp's vendor list. (not read: failed)
- [Perplexity Computer guide for product managers](https://www.news.aakashg.com/p/perplexity-computer-guide-product-managers) — Paid extended version with seven more PM workflows. (not read: paywall)

### Mike Krieger on building with AI

- [Mike Krieger in conversation with Dan Shipper](https://www.youtube.com/watch?v=KRv9GpJYrUA) — Krieger argues the bottleneck has moved from building to deciding what to cut, warns against "indoor trees" never exposed to real users, and expects agent-native software and small teams to win. (not read: failed)
- [Takeaways thread](https://x.com/aakashgupta/status/2036900449274765525) — The author's summary of that conversation. (not read: failed)

## Packages and tools

- [Perplexity Computer](https://www.perplexity.ai/computer) — Cloud multi-agent system: orchestrator, ~19 models, Firecracker microVM sandbox, 400+ connectors, skills, scheduled tasks, credit-based pricing. · area: ai-llm
- [OpenClaw](https://openclaw.ai/) — Locally run open-source agent with direct filesystem access, the comparison point throughout. · area: ai-llm
- [Manus](https://manus.im/) — General-purpose cloud agent product. · area: ai-llm
- [LiteLLM](https://github.com/BerriAI/litellm) — Python LLM gateway/router; a poisoned release exfiltrated credentials on install. · area: ai-llm
- [TurboQuant](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/) — Google Research KV-cache and vector quantization method (6x memory cut, up to 8x faster attention). · area: ai-llm
- [Firecracker](https://github.com/firecracker-microvm/firecracker) — AWS's microVM technology, used here to isolate each agent task. · area: devops-infra
- [Plaid](https://plaid.com/) — Financial account linking API, used as a connector for brokerage data. · area: utilities
- [Amazon Selling Partner API](https://developer-docs.amazon.com/sp-api/) — Amazon seller API, available as a native connector. · area: utilities

## Worth learning next

- Cost controls for multi-agent systems you build: caps on sub-agents, sources and retries, plus a plan-then-confirm checkpoint.
- Dependency supply-chain defences for Python/Node AI stacks (pinning, lockfile review, install-script restrictions) after the LiteLLM incident.
- KV-cache quantization and why it matters for LLM serving memory and throughput.

## Source

- Issue on the web: https://www.aibyaakash.com/p/perplexity-computer-guide
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d30f0b0e35be70)
