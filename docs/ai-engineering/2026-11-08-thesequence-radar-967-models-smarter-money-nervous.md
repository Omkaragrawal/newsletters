---
title: "The Sequence Radar - Issue #967: Last Week in AI: The Models Got Smarter. The Money Got Nervous."
source: "TheSequence"
date: 2026-11-08
topic: ai-engineering
tags: [ai-news, context-engineering, security, mixture-of-experts]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-967-last"
gmail_thread: "1a1bb11da66310b9"
---

## Summary
The editorial contrasts a sharp AI-led tech selloff with a week of capable releases: a cheaper Gemini video model with conversational editing, OpenAI's GPT-6 Cyber for authorized vulnerability work under gated access, and Thinking Machines' Inkling 2 Small, a 594B-parameter mixture-of-experts model with 17B active parameters. The research section is the most useful part for engineers, covering verifiable LLM inference proofs, automated kernel exploit discovery, formal verification of agent-written code, and evidence that agents rarely need very long context windows.

## Key takeaways
- NVIDIA research found that frequent context compaction and selective file reading keep agent contexts around 7K-9K tokens while matching full-context accuracy, and serving 256K context costs several times more per token than 16K.
- Microsoft and GitHub Next's PDD Kit turns plain-language intent into formal Rust specs, using mutation checks to make sure specs are strong enough to reject planted bugs.
- Security-focused models are being released with identity checks and approved-customer access rather than open availability.
- Mixture-of-experts lets a very large model run only a fraction of its parameters per token, so "small" can mean small active compute.
- Several deals point at agent infrastructure: S3-compatible storage for agents, startups securing agent access to company systems, and coding-agent tooling acquisitions.

## Links

### AI research

- [Provable inference](https://www.anthropic.com/research/provable-inference) — Anthropic describes FlashProve, a zkSNARK system that proves a given model actually produced a given output. It reaches about 110 tokens per second on one H100 with proofs of roughly 19 MB, at about 70 to 95 times the GPU cost of plain inference.
- [A thousand fewer paths to root](https://openai.com/index/a-thousand-fewer-paths-to-root/) — OpenAI reports an autonomous pipeline that found and wrote 948 working local privilege escalation exploits in the Linux kernel for about $1.2M, and the fixes that followed.
- [PLatour and PACT](https://arxiv.org/abs/2611.06976) — A paper on agent training signals; its PACT-Check test shows that reported gains can come from signals that carry no real information, so evaluations need controls.
- [Formally verifying agent-written full-stack web apps with PDD Kit](https://www.microsoft.com/en-us/research/blog/formally-verifying-agent-written-full-stack-web-apps-with-pdd-kit/) — Microsoft Research has agents write Verus specifications alongside Rust code, shown on the login flow of a Pet Store app, so correctness is machine-checked rather than only tested.
- [You don't need long context](https://arxiv.org/abs/2611.05306) — Argues that compacting an agent's history costs little accuracy compared with very long context windows, and proposes semantic state space models as the alternative.
- [Recursa](https://arxiv.org/abs/2611.04035) — A recursive agent scaffold that lifts open models on the Harvey LAB legal benchmark, from 30% to 55% with DeepSeek and from 35% to 46% with Qwen.

### AI tech releases

- [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) — Thinking Machines releases a 594B-parameter mixture-of-experts model with 17B active parameters and image input.
- [Introducing Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) — Google's faster video model makes 15-second clips, supports editing by conversation and is 30% cheaper at $0.07 per second.
- [Introducing GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) — OpenAI's security-tuned model, credited with 81 Firefox bugs and the kernel exploit work, offered to vetted defenders through its Daybreak Red access programme.

### AI news

- [Palo Alto Networks in talks to buy Clutch for $500M](https://techcrunch.com/2026/11/05/palo-alto-networks-in-talks-to-buy-ai-agent-security-startup-clutch-for-500m/) — TechCrunch reports a deal for an AI-agent security startup at roughly 50 times its annual recurring revenue.
- [Dropbox's next chapter](https://blog.dropbox.com/topics/company/dropboxs-next-chapter) — Dropbox lays out a plan that pairs AI inside files with DBX Agent Cloud, S3-compatible storage aimed at AI agents.
- [Dropbox 8-K filing](https://www.sec.gov/Archives/edgar/data/1467623/000146762326000056/dbx-20261103.htm) — The SEC filing behind the plan, recording Dropbox's purchase of Tigris for about $350M in cash.
- [Qualcomm sinks after earnings, leading postelection chip sell-off](https://www.cnbc.com/2026/11/05/qualcomm-earnings-chip-stocks-election.html) — CNBC on Nvidia and Qualcomm each falling more than 9% as fears of a slower AI build-out after the midterm elections hit chipmakers.
- [Magnificent 7 loses $1 trillion](https://www.cnbc.com/2026/11/05/stock-market-selloff-ai-fears.html) — CNBC's numbers from the same day: the Nasdaq fell 5.5%, its worst day since April 2025, and Nvidia alone shed about $440B in value.
- [Conductor announcement](https://conductor.build/announcement) — Conductor says it is joining Meta, will keep Conductor Cloud running after all, and has not sold user data.
- [Meta acquires AI coding startup Conductor](https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/) — TechCrunch on the deal for the tool that runs teams of coding agents in parallel, first reported with a November 20 cloud shutdown.
- [fal Series E and F](https://fal.ai/blog/series-e-f) — fal announces two back-to-back rounds, a Series E led by Sequoia and a Series F with Bessemer and NVIDIA.
- [fal doubles its valuation to $16B](https://techcrunch.com/2026/11/03/ai-inference-startup-fal-doubles-its-valuation-to-16b-as-demand-surges/) — TechCrunch: $1.3B raised at $16B on more than $800M annualised revenue, though inference margins stay thin.
- [42ai](https://42ai.com/) — The company's site pitches a behavioural world model for brokerages, payments and security teams.
- [42ai comes out of stealth with $62.5M](https://techcrunch.com/2026/11/02/42ai-comes-out-of-stealth-with-62-5m-and-a-world-model-that-can-predict-human-behavior/) — TechCrunch on the seed round for a model that predicts human behaviour, and the ethical questions it raises.
- [Elon Musk on Grok limits](https://x.com/elonmusk/status/2116992258520064397) — Per the newsletter, a post explaining that Grok usage limits were tightened because serving costs were too high. (not read: failed)
- [Musk throttles Grok bot limits](https://techcrunch.com/2026/11/02/elon-musk-throttles-grok-bot-limits-due-to-unsustainably-high-costs/) — TechCrunch confirms the lower limits were a deliberate cost decision, not an outage.
- [Shield AI to acquire Echodyne](https://shield.ai/shield-to-acquire-echodyne-in-a-transaction-valued-at-5-3-billion-and-raise-2-5-billion-at-a-28-8-billion-valuation/) — Shield AI buys the radar maker in a $5.3B deal and raises $2.5B at a $28.8B valuation.
- [OpenAI to acquire Pierre](https://openai.com/index/openai-to-acquire-pierre/) — OpenAI buys the team behind Code Storage and the Trees and Diffs libraries, and says the open-source projects stay open.
- [OpenAI reportedly raises an additional $11 billion](https://techcrunch.com/2026/11/06/openai-reportedly-raises-an-additional-11-billion-at-a-1-25-trillion-valuation/) — TechCrunch on a further $11B at a $1.25T valuation.

## Packages and tools

- [FlashProve](https://www.anthropic.com/research/provable-inference) — zkSNARK system that proves which model produced an output. · area: security
- [PDD Kit](https://www.microsoft.com/en-us/research/blog/formally-verifying-agent-written-full-stack-web-apps-with-pdd-kit/) — Microsoft Research kit for agents that write formally verified full-stack web apps. · area: testing
- [Verus](https://github.com/verus-lang/verus) — Verification tool for Rust used by PDD Kit to check agent-written code against specs. · area: testing
- [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small/) — Thinking Machines' 594B (17B active) mixture-of-experts model with image input. · area: ai-llm
- [Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/) — Google video model; this release adds conversational edits and cuts price by 30%. · area: ai-llm
- [GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/) — OpenAI's security-focused model for vetted defenders. · area: security
- [Conductor](https://conductor.build/announcement) — App for running several coding agents in parallel, now part of Meta. · area: ai-llm
- [Pierre Trees and Diffs](https://openai.com/index/openai-to-acquire-pierre/) — Open-source code-tree and diff rendering libraries whose team joins OpenAI. · area: frontend-ui
- [DBX Agent Cloud](https://blog.dropbox.com/topics/company/dropboxs-next-chapter) — Dropbox's S3-compatible storage for AI agents, built on its Tigris purchase. · area: devops-infra

## Worth learning next
- Apply context compaction in your own LLM features: summarize history and fetch only needed files instead of sending full conversations.
- Learn the basics of mutation testing as a way to check whether your tests (or specs) actually catch bugs.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-967-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1bb11da66310b9)
