---
title: "Opus 5.6 ships, the OpenAI model you can't buy, 400 robots doing dishes"
source: "The Coding Gopher"
date: 2026-12-25
topic: ai-engineering
tags: [ai-news, llm-models, supply-chain-security, agent-security, digest]
link: "https://thecodinggopher.substack.com/p/weekly-roundup-claude-opus-5-6-gpt-ada-gemini-helium"
gmail_thread: "1a2ae27a85972759"
---

## Summary

The Weekly Merge for the week of Dec 21: Anthropic's Opus 5.6 and Sonnet 5.6 at unchanged prices, OpenAI's partners-only GPT-Ada under a new Voyager program, Google's cheaper Gemini Helium, and Figure's 400-robot five-minute learning loop. The engineering section covers a credential stealer shipped in pymilvus 3.0.6 through the project's own release pipeline, what Anthropic's 85,077 AI-written bug reports actually got fixed, and Google DeepMind's rules-then-judge firewall for agent actions. The paid deep dives are cut, but the free part includes the author's three to-dos for the week.

## Key takeaways

- Trusted Publishing proves which pipeline built a package, not that its code is safe: pymilvus 3.0.6 (about 3.3M downloads a month) got a 163-line credential stealer via a commit from the project's own CI bot account and was published by the normal release workflow. On import it read env vars, cloud, Kubernetes and Vault credentials and AI coding CLI configs. Guard accounts that can push to release branches like production credentials.
- Copy Google DeepMind's agent-firewall shape: cheap deterministic rules first, an LLM judge only when rules can't decide, then Allow / Ask / Deny, plus provenance tracking of files and data across the session to catch multi-step attacks. Reported nearly 3x fewer successful prompt injections with about 99% of actions passing untouched.
- Compare models on cost per solved task, not price per token: Opus 5.6 (/0 per M tokens) and Sonnet 5.6 (/0) keep their prices, Gemini Helium (.50/.50, 1M context) is 25% below Sonnet and claims over 40% fewer output tokens than its predecessor. Opus 5.6 has thinking always on, so remove settings that disable it when you upgrade.
- AI bug reports at scale: 85,077 reports to 594 projects, 25% patched (36% for high or critical, median 4.7 days). Claude-written patches merged unchanged were reverted or corrected 0.2% of the time within 14 days, against 2.3% for maintainer-written fixes, at about $79 per report.
- Two-tier model market: OpenAI's strongest model (GPT-Ada) goes only to selected partners; GPT-6.2 Cyber reached arbitrary code execution in 82.7% of ExploitBench Plus cases, so patch latency is now a security metric.
- Small open models (under 40B, runnable on a 48GB laptop) match frontier capability about 11 months later (Epoch), so what needs an API today should run locally in about a year.
- Cloudflare saw incident-response calls up 3,000% since Dec 1, with AI-driven attackers targeting staging and preview sites: put non-production behind login and rate-limit by token, not IP.

## Links

### The four stories that matter most

- Anthropic ships Claude Opus 5.6 and Sonnet 5.6 — Same prices as before, Opus 5.6 at 73.0% on Terminal-Bench 4.1, better vision and computer use, a new 3D Builds artifact type, Sonnet 5.6 as the Free-plan default, and a 2.5x faster Opus mode at double price. (not read: from issue text; redirect-only link)
- OpenAI launches Voyager, and GPT-Ada is partners-only — Gated access program; GPT-Ada's RISC-V core designs averaged 5x reference throughput and agents built a JS engine with over 98% conformance in two days; rated Critical for cybersecurity. (not read: from issue text; redirect-only link)
- Google releases Gemini Helium — $1.50/$7.50 per M tokens, 1M context, higher intelligence index than Hydrogen and a lower prompt-injection success rate; live in the Gemini API, AI Studio and Antigravity. (not read: from issue text; redirect-only link)
- Figure puts 400 humanoids in a five-minute learning loop — The fleet uploads successes and failures every five minutes, Figure fine-tunes and pushes a new policy over the air: CI/CD for robot behaviour. (not read: from issue text; redirect-only link)

### Headlines and launches

- OpenAI's GPT-6.2 Cyber writes working exploits — Released to a restricted customer tier; strong arbitrary-code-execution rates on ExploitBench Plus. (not read: from issue text; redirect-only link)
- ChatGPT voice can now see: GPT-Live-1.2 — Full-duplex video in voice mode, with screen sharing on mobile and a speech_eagerness API parameter. (not read: from issue text; redirect-only link)

### Engineering and research

- pymilvus 3.0.6 shipped a credential stealer through the official release pipeline — How the malicious commit came in through the CI bot account and was flagged by Socket about 3.5 minutes after release. (not read: from issue text; redirect-only link)
- Anthropic: what 85,077 Claude bug reports actually fixed — Patch rates, time to fix, rollback rates and cost of its OSS Scanner. (not read: from issue text; redirect-only link)
- Google DeepMind puts a firewall in front of agent actions — Rules, then an LLM judge, then Allow/Ask/Deny, with data provenance tracking. (not read: from issue text; redirect-only link)

### Tools worth trying

- Mistral 5 Nano — Open-weights public preview, 95B total / 6.7B active, 1M context, very cheap on the API; check its licence before shipping. (not read: from issue text; redirect-only link)

### Jobs, money and industry

- Epoch: small open models reach the frontier 11 months later — Average lag of 11.2 months (90% CI 9.8 to 12.2) on the Epoch Capabilities Index. (not read: from issue text; redirect-only link)

### Quick links

- ChatGPT for Financial Services — OpenAI's internal investment-banking task results. (not read: from issue text; redirect-only link)
- Micron's fiscal Q1 — Record revenue and margins as memory becomes the AI bottleneck. (not read: from issue text; redirect-only link)
- Export Controls Modernization Act passes the House — Vote on Dec 21. (not read: from issue text; redirect-only link)
- Cloudflare: incident response calls up 3,000% since Dec 1 — Attackers target staging and preview sites; one read-only token pulled 28 GB in about 10 hours. (not read: from issue text; redirect-only link)
- Claude Conjectures — A catalogue of several hundred candidate biology discoveries with up to $100M in grants to test them. (not read: from issue text; redirect-only link)
- Two physics preprints made with GPT-Ada — Research produced with the gated model. (not read: from issue text; redirect-only link)

## Packages and tools

- [pymilvus](https://pypi.org/project/pymilvus/) — Python client for the Milvus vector database; version 3.0.6 carried a credential stealer, so pin 3.0.5 and rotate keys if it was installed. · area: security
- [Socket](https://socket.dev/) — Supply-chain scanner that flagged the malicious pymilvus release minutes after publication. · area: security
- [Gemini Helium](https://aistudio.google.com/) — Google's new lower-cost model, available in Google AI Studio and the Gemini API. · area: ai-llm
- [Antigravity](https://antigravity.google/) — Google's agentic IDE, where the agent-action firewall first rolls out. · area: ai-llm
- [Mistral 5 Nano](https://huggingface.co/mistralai) — Open-weights mixture-of-experts preview from Mistral. · area: ai-llm

## Worth learning next

- Hardening an npm release pipeline the same way: protected release branches, provenance plus code review on CI-bot commits, and install-time scanning, since npm Trusted Publishing has the same limit.
- Building a policy layer in front of a Node.js agent's tool calls: deterministic allow/deny rules first, LLM judge as fallback.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/weekly-roundup-claude-opus-5-6-gpt-ada-gemini-helium
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2ae27a85972759)
