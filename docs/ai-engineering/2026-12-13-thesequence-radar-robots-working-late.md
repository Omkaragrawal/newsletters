---
title: "The Sequence Radar: The Robots Are Working Late. The Bulldozers Are Parked."
source: "TheSequence"
date: 2026-12-13
topic: ai-engineering
tags: [ai-news, long-running-agents, subagents, agent-security, benchmarks]
link: "https://thesequence.substack.com/p/the-sequence-radar-the-robots-are"
gmail_thread: "1a26f4aec897c60c"
---

## Summary

The editorial sets two kinds of time against each other: OpenAI's GPT-6.3 Astra can now spend up to a day on one problem, and Meta's Muse Ember 1.1 makes retries cheap, while a data-centre builder paused construction over financing. The research section covers agent benchmarks for AI research and cryo-EM analysis, and the news section is mostly funding rounds, including network-layer least privilege for agents.

## Key takeaways

- Long time budgets are now an API knob: OpenAI's persistent reasoning (beta, Responses API) gives Astra up to 24 hours on one goal, and its chip-kernel benchmark rose from 60.8% at max effort to 76.5% with a day. Run it in background mode and poll; queue and tool-wait time count toward the deadline.
- Small "subagent" models change the cost maths: Muse Ember 1.1 scores 40.8 vs 36.1 on the Artificial Analysis index while cost per task drops from 13.6 to 7.7 cents, even though it emits more tokens. Cheaper retries can still raise the total bill if you run more of them.
- Agents are far from automating frontier model training: on Mini-Frontier-Lab's 29 tasks the best of 8 frontier models hit the expert bar 3.4% of the time (pass@1).
- Least privilege for agents can live in the network path: Formal's forward and reverse proxies check each request against who (user or agent), which process and which task, and inject credentials so agents never hold secrets.
- Speech-to-text got new options: Cohere Transcribe 2 (open weights, 14 languages) and Gemini Transcribe for 8-hour batch and live voice agents.

## Links

### Editorial

- [Persistent reasoning guide](https://developers.openai.com/api/docs/guides/persistent-reasoning) — Beta Responses API mode: set a deadline of up to 24h, add the hosted clock tool, leave effort unset and usually run in background mode. Runs past the deadline end incomplete; it costs more tokens and doesn't work with the Conversations API, truncation or multi-agent.
- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) — Native audio and video input plus persistent mode in Codex and the API; persistent mode lifts open math problems to 78.5% and KernelGen to 76.5%. Available as `gpt-6.3-astra` at unchanged pricing.
- [Muse Ember 1.1](https://research.meta.ai/blog/muse-ember-1-1) — Meta's efficiency model for agent, coding and multimodal work: 40.8 on the Artificial Analysis index at $0.077 per task, pitched as a subagent under a larger planner model.
- [Artificial Analysis on Muse Ember 1.1](https://artificialanalysis.ai/articles/muse-ember-1-1/) — Independent index results: more output tokens per task than its predecessor but a lower bill. (not read: from issue text)
- [Nscale pauses West Virginia campus](https://www.reuters.com/business/nscale-temporarily-pause-work-west-virginia-ai-campus-over-financing-delays-2026-12-10/) — Construction halted until financing is secured. (not read: from issue text)
- [Nscale financing woes hit Dell shares](https://www.reuters.com/business/dell-shares-slide-nscale-financing-woes-put-ai-data-center-project-hold-2026-12-11/) — Work expected to resume once funding lands, hoped for Q1 2027. (not read: from issue text)
- [AI stocks sell off](https://www.investing.com/news/economy-news/stocks-sell-off-with-ai-shares-bonds-get-safe-haven-bid-5077961) — Nasdaq down 3% after a Fed rate hike and the Nscale news. (not read: from issue text)
- [Caterpillar generator order](https://www.caterpillar.com/en/news/corporate-press-releases/h/aip-boyd-cat.html) — Two gigawatts of gas generators for the campus's first phase. (not read: from issue text)
- [Nscale compute agreements (SEC filing)](https://www.sec.gov/Archives/edgar/data/2110365/000119312526458722/ck0002110365-20261112.htm) — Filing behind the up-to-$44.6B compute deals with Anthropic. (not read: from issue text)
- [Exhibit 10.25 of Nscale's IPO filing](https://www.sec.gov/Archives/edgar/data/2110365/000119312526395475/ck0002110365-ex10_25.htm) — Terms under which the buyer pays only for accepted capacity and can walk away from late blocks. (not read: from issue text)

### AI research

- [Structure-based prediction of kinase signalling across evolution](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf) — AlphaFold Kinome predicts which kinases act on which protein sites by modelling both in 3D. (not read: from issue text)
- [CryoAnalysisBench](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) — 100 tasks testing agents on cryo-EM data analysis; near-expert on several datasets, much weaker on small or asymmetric complexes. (not read: from issue text)
- [Recursive Self-Improvement and the Pace of AI Progress](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf) — An economic model of recursive self-improvement applied to Anthropic's capabilities index. (not read: from issue text)
- [Mini-Frontier-Lab](https://arxiv.org/abs/2612.17333) — Benchmark of 29 long-horizon tasks on an 8-GPU node where agents build an LLM from pre-training to RLHF; the best model meets the expert bar only 3.4% of the time.
- [Nemotron-Cascade](https://openreview.net/forum?id=96v36aMNTx) — Domain-by-domain cascaded RL for a general reasoning model; the 14B model beats its SFT teacher on LiveCodeBench, with open recipes. (not read: from issue text)
- [Proof of the symmetric q-stability conjecture](https://arxiv.org/abs/2612.11578) — A maths result developed with heavy LLM help and formally verified in Lean 4. (not read: from issue text)

### AI tech releases

- [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2) — Open-weight speech recognition for 14 languages, top open model on the Open ASR leaderboard. (not read: from issue text)
- [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — Google's image model with single-object edits, transparent backgrounds and layers. (not read: from issue text)
- [MAI Code 2.1](https://x.com/MicrosoftAI/status/2131059553689280603) — Microsoft's in-house coding model, about GPT-6.2 Astra level at a tenth of the cost per task, coming to GitHub Copilot. (not read: from issue text)
- [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) — Batch (up to 8 hours) and live speech-to-text models for voice agents. (not read: from issue text)

### AI news

- [Concept: introducing Operator](https://concept.dev/blog/introducing-operator) — An agent onboarded into a role like a new hire; $18M seed. (not read: from issue text)
- [Formal: least privilege for a world of agents](https://www.formal.ai/blog/least-privilege-for-a-world-of-agents/) — A forward proxy on devices and a reverse proxy in infrastructure inspect every connection and request, apply per-agent, per-process, per-task policy, and hold credentials so agents never see them.
- [Nscale drops Anyscale deal](https://www.bloomberg.com/news/articles/2026-12-09/nscale-axes-1-65-billion-anyscale-deal-in-deepening-cash-crunch) — The $1.65B acquisition is off; the two will partner instead. (not read: paywall)
- [Giga Energy raises $465M](https://www.gigaenergy.com/news/giga-energy-raises-465m) — Funding for factory-built modular AI data centres. (not read: from issue text)
- [Mecka Series C](https://x.com/joshavata/status/2130358491034554688) — Robotics data company collecting first-person video and tactile data. (not read: from issue text)
- [Exa Series D](https://exa.ai/blog/announcing-series-d) — AI search expanding beyond the web into datasets like flight status and financial documents. (not read: from issue text)
- [Muse for Small Business connectors](https://business.meta.com/news/more-ways-to-grow-your-small-business-with-muse/) — Seven business connectors and approval steps for owners. (not read: from issue text)
- [Valkai launch](https://www.valkai.com/blog/valkai-launches-with-more-than-250-million) — Agent systems for life sciences work. (not read: from issue text)
- [World Mechanics letter from the CEO](https://worldmechanics.ai/blog/letter-from-our-ceo/) — Interpretability for physical-world AI models. (not read: from issue text)
- [Astrocade funding](https://www.astrocade.com/blog/astrocade-125-million-funding) — AI game-creation platform's monthly players tripled. (not read: from issue text)

## Packages and tools

- [OpenAI Responses API persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) — Beta mode giving a model up to 24h on one goal, with a hosted clock tool and background polling. · area: ai-llm
- [Formal](https://www.formal.ai/) — Proxy-based access control that enforces least privilege for AI agents and injects credentials per request. · area: security
- [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2) — Open-weight multilingual speech recognition models. · area: ai-llm
- [Lean 4](https://lean-lang.org/) — Proof assistant used to formally verify the AI-assisted maths proof. · area: utilities

## Worth learning next

- Designing long-running agent jobs in a Node.js backend: background runs, polling or webhooks, deadlines and idempotent continuation.
- Planner plus cheap subagent patterns and how to measure cost per task, not per token.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-the-robots-are
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26f4aec897c60c)
