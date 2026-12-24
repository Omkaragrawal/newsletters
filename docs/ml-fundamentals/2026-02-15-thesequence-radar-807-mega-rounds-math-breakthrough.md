---
title: "The Sequence Radar #807: Last Week in AI: From Mega-Rounds to Mathematical Breakthrough"
source: "TheSequence"
date: 2026-02-15
topic: ml-fundamentals
tags: [ai-research, ai-agents, open-weight-models, prompt-injection, benchmarks, ai-news]
link: "https://thesequence.substack.com/p/the-sequence-radar-806-last-week"
gmail_thread: "19c6135004edbd45"
---

## Summary

TheSequence's weekly AI recap. The editorial covers Anthropic's $30B Series G (Claude Code said to be at a $2.5B revenue run rate), OpenAI's GPT-5.3-Codex and the Cerebras-hosted Codex-Spark at over 1,000 tokens per second, two efficient Chinese mixture-of-experts releases (GLM-5 and MiniMax M2.5) scoring near the top of SWE-bench Verified, and DeepMind's Aletheia math research agent. The research section lists six papers on how-to evaluation, prompt-injection defence, agent negotiation, autonomous math research, streaming speech recognition and asynchronous agent benchmarks, followed by a long list of funding news.

## Key takeaways

- DeepMind's Aletheia wraps Gemini Deep Think in a generator-verifier-reviser loop so the model checks and fixes its own proofs in natural language; it scored 95.1% on IMO-Proof Bench and produced a research paper, yet DeepMind's own taxonomy still rates it below landmark-level research.
- Open-weight MoE models are closing on frontier coding scores with few active parameters: GLM-5 (744B total, 40B active, MIT licence, trained on Huawei Ascend) reports 77.8% on SWE-bench Verified, and MiniMax M2.5 (10B active) reports 80.2%.
- CausalArmor defends agents against indirect prompt injection by sanitising only when attribution shows untrusted content dominating the user's intent, keeping latency low instead of filtering every tool result.
- GAIA2 shows agents still struggle when the environment changes on its own clock; the best model, GPT-5, reached only 42% overall.
- OpenAI says GPT-5.3-Codex helped debug its own training and that every internal pull request now gets an AI review before a human sees it.

## Links

### AI research

- [How2Everything: Mining the Web for How-To Procedures to Evaluate and Improve LLMs](https://arxiv.org/html/2602.08808v1) — Ai2 mines 351K real procedures from the web and introduces How2Score, an LLM-judge that flags critical step failures and agrees with humans 80.5% of the time. (not read: fetch limit)
- [CausalArmor: Efficient Indirect Prompt Injection Guardrails via Causal Attribution](https://arxiv.org/html/2602.07918v1) — Google Cloud AI Research triggers sanitisation only when causal attribution shows untrusted content taking over from the user's intent, with near-zero attack success and little utility loss. (not read: fetch limit)
- [AgenticPay: A Multi-Agent LLM Negotiation System for Buyer-Seller Transactions](https://arxiv.org/html/2602.06008v1) — A UC Berkeley benchmark for multi-round buyer-seller negotiation between agents; open-weight models trail proprietary ones and buyer agents are systematically weaker. (not read: fetch limit)
- [Towards Autonomous Mathematics Research](https://arxiv.org/html/2602.10177v2) — DeepMind's Aletheia agent iteratively generates, verifies and revises proofs, wrote a paper on its own and settled several Erdős database problems. (not read: fetch limit)
- [Voxtral Realtime: High-Fidelity Streaming Speech Recognition with Sub-Second Latency](https://arxiv.org/html/2602.11298v1) — Mistral's natively streaming ASR model reaches offline-level accuracy at about 480 ms latency using delayed-streams modelling and a causal audio encoder, released under Apache 2.0. (not read: fetch limit)
- [GAIA2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments](https://arxiv.org/abs/2602.11964) — Meta's benchmark puts agents in environments that change independently of their actions; top models top out around 42%. (not read: fetch limit)

### AI tech releases

- [Introducing GPT-5.3-Codex-Spark](https://openai.com/index/introducing-gpt-5-3-codex-spark/) — Preview of a GPT-5.3-Codex variant tuned for Cerebras wafer-scale hardware for very fast coding inference. (not read: fetch limit)
- [GLM-5](https://z.ai/blog/glm-5) — Z.ai's new flagship agentic MoE model, open-weight under MIT. (not read: fetch limit)
- [MiniMax M2.5](https://www.minimax.io/news/minimax-m25) — MiniMax reports 80.2% on SWE-Bench Verified, 51.3% on Multi-SWE-Bench and 76.3% on BrowseComp, finishing SWE-Bench runs 37% faster than M2.1 and costing about $1 per hour at 100 tokens per second.

### AI radar (funding and business news)

- [Cohere surpasses 2025 revenue target](https://www.indexbox.io/blog/cohere-surpasses-2025-revenue-target-nears-potential-2026-ipo/) — Cohere reportedly passed a $240M run rate ahead of a possible 2026 IPO. (not read: fetch limit)
- [Anthropic raises $30 billion Series G](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation) — Round led by GIC and Coatue at a $380B post-money valuation. (not read: fetch limit)
- [Modal Labs in talks at $2.5B valuation](https://techcrunch.com/2026/02/11/ai-inference-startup-modal-labs-in-talks-to-raise-at-2-5b-valuation-sources-say/) — The inference platform would more than double its valuation in five months. (not read: fetch limit)
- [Meridian raises $17 million](https://www.tipranks.com/news/private-companies/meridian-raises-17-million-to-build-ai-driven-financial-modeling-workspace) — Seed round for an IDE-style agentic spreadsheet for deterministic financial modelling. (not read: fetch limit)
- [Vega raises $120 million Series B](https://pulse2.com/vega-120-million-series-b-raised-for-expanding-detection-and-response-platform/) — Funding to scale an autonomous threat detection and response platform. (not read: fetch limit)
- [Former GitHub CEO raises $60M seed](https://techcrunch.com/2026/02/10/former-github-ceo-raises-record-60m-dev-tool-seed-round-at-300m-valuation/) — Thomas Dohmke's new startup on autonomous software-engineering agents, valued at $300M. (not read: fetch limit)
- [Runway Series E funding](https://runwayml.com/news/runway-series-e-funding) — $315M at a $5.3B valuation to build world models for video. (not read: fetch limit)
- [Crypto.com CEO buys ai.com](https://incrypted.com/en/crypto-com-ceo-bought-a-domain-for-70-million-and-launched-a-platform-for-creating-ai-agents/) — $70M domain purchase for a consumer platform to create personal AI agents. (not read: fetch limit)
- [Benchmark's $225M Cerebras bet](https://cryptorank.io/news/feed/6194b-benchmark-225m-funds-cerebras-bet) — Special-purpose vehicles to lead a $1B investment in Cerebras at a $23B valuation. (not read: fetch limit)
- [Shield AI in talks to raise $1 billion](https://ng.investing.com/news/company-news/shield-ai-in-talks-to-raise-1-billion-at-12-billion-valuation--bloomberg-93CH-2342186) — Defence autonomy firm would be valued at $12B. (not read: fetch limit)
- [Tencent's AI lag fuels $173 billion stock rout](https://www.bloomberg.com/news/articles/2026-02-12/tencent-s-ai-lag-fuels-173-billion-stock-rout-as-rivals-thrive) — Investors worry Tencent trails domestic AI rivals. (not read: paywall)
- [Nvidia to lease a large US data center](https://www.techinasia.com/news/nvidia-reportedly-plans-to-lease-large-us-data-center) — A 200 MW Nevada site financed by a $3.8B junk-bond issue. (not read: fetch limit)
- [nScale signs $1.4bn delayed draw term loan](https://www.nscale.com/press-releases/nscale-signs-1-4bn-delayed-draw-term-loan) — GPU cloud loan from PIMCO and Blue Owl to expand European AI infrastructure. (not read: fetch limit)
- [nScale secures $1.4 billion loan](https://phemex.com/news/article/nscale-secures-14-billion-loan-for-ai-infrastructure-expansion-60278) — News coverage of the same nScale financing. (not read: fetch limit)
- [Mistral invests €1.2 billion in Swedish AI data center](https://www.bloomberg.com/news/articles/2026-02-11/mistral-invests-1-2-billion-in-swedish-ai-data-center-buildout) — A major European data center build for AI sovereignty. (not read: paywall)

## Packages and tools

- [GLM-5](https://z.ai/blog/glm-5) — Z.ai's 744B-parameter (40B active) open-weight MoE model under MIT licence, aimed at agentic and coding work. · area: ai-llm
- [MiniMax M2.5](https://www.minimax.io/news/minimax-m25) — MiniMax's efficient agentic MoE model with 10B active parameters, strong on SWE-Bench Verified. · area: ai-llm
- [GPT-5.3-Codex-Spark](https://openai.com/index/introducing-gpt-5-3-codex-spark/) — Fast OpenAI coding model served on Cerebras WSE-3. · area: ai-llm
- [Voxtral Realtime](https://arxiv.org/html/2602.11298v1) — Mistral's open streaming speech-recognition model with sub-second latency. · area: ai-llm

## Worth learning next

- Generator-verifier loops for your own agents: add a verifier step before an LLM's output is acted on in a Node.js workflow.
- Prompt-injection defence for tool-using agents: where to sanitise untrusted tool output without slowing every call.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-806-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6135004edbd45)
