---
title: "The Sequence Radar - Issue #958: Last Week in AI: Cheap Intelligence, Expensive Ambitions"
source: "TheSequence"
date: 2026-10-25
topic: ai-engineering
tags: [digest, llm-inference, rag, formal-verification, ai-research]
link: "https://thesequence.substack.com/p/the-sequence-radar-issue-958-last"
gmail_thread: "1a172c4ddf88e6f5"
---

## Summary

The weekly radar's editorial argues that cheaper inference is being used to justify ever larger infrastructure spending, using DeepSeek's open-sourced inference framework, NVIDIA's modular AI factory design and large AI capital spending reported by Meta and SpaceX. The research section summarises papers on self-improving coding agents, RAG pipeline composition, low-resource language coding benchmarks and LLM-written formal proofs. Tool releases include DeepSeek's DeepInfer, NVIDIA Run:ai going open source and Google Cloud's microVM service for agents. The rest is funding and earnings news.

## Key takeaways

- DeepInfer, released under Apache 2.0, uses speculative decoding, expert parallelism for mixture-of-experts models and scheduling overlapped with compute; operators still need their own caching and load balancing for a full service.
- An IBM and Weizmann study of 450 RAG configurations found retrieval gains do not add up (47% predicted, 17% realised), faithfulness gains roughly do, and the best pipeline on small corpora fell 13.7% behind at 200K documents.
- Jointly optimising an agent's harness and its policy model beat optimising either alone on coding benchmarks.
- Anthropic and Theorem used Claude to write machine-checked proofs that 239 entry points in 123 fuzzed open-source libraries never crash on bounded inputs, while noting the proofs rely on stated assumptions.
- NVIDIA open-sourced Run:ai, its Kubernetes GPU scheduler with fair-share scheduling and fractional GPU allocation.
- Google Cloud announced a hardware-isolated microVM service for running agents, with an open-source runtime for GKE.

## Links

### AI research

- [Self-Evolving Coding Agents via Harness-Policy Optimization](https://arxiv.org/abs/2610.22791) — Self-HPO alternates between improving a coding agent's harness and RL-training its policy, with the policy proposing harness changes after studying its own failures. It lifts Qwen3.5-35B-A3B's average resolve rate from 57.8% to 64.8%, more than either half alone.
- [Cola2: Co-Adaptive Hierarchical Language Modeling](https://arxiv.org/abs/2610.31305) — A hierarchical language model that compresses text spans into continuous latents and decodes them with a diffusion decoder. An unfinished checkpoint trained on 346B tokens beats Llama-3-8B on HellaSwag and StoryCloze with a far smaller budget.
- [Foundation4D: Towards a unified perception and reconstruction model for autonomous vehicles](https://arxiv.org/abs/2610.30340) — NVIDIA's single feed-forward model for depth, 3D detection, occupancy and Gaussian reconstruction from multi-camera driving video, reporting top results on Waymo, nuScenes and OpenOccupancy.
- [SplatLab: Autonomous Scientific Discovery for 3DGS Research](https://arxiv.org/abs/2610.30468) — An autonomous research loop for 3D Gaussian Splatting, from literature review to experiments and paper writing, that found methods improving PSNR by 0.18 to 3.78 dB over baselines.
- [Agent World Model in the Wild: Computer-Use Agent Environment Synthesis](https://arxiv.org/abs/2610.26828) — WildAWM generates synthetic computers spanning GUIs, MCP services and CLIs using only open models. Agents trained only there improve on 8 unseen benchmarks, and its 341 long tasks stump even frontier models 40% of the time.
- [Retrieval Augmented Generation Compositionality](https://arxiv.org/abs/2610.29722) — IBM's LASAGNA framework tests 450 RAG pipeline configurations and shows retrieval tricks do not add up (47% predicted gain, 17% real) and that the best pipeline changes as the corpus grows.
- [Advancing Coding in Low-Resource Programming Languages](https://openai.com/index/low-resource-programming-languages/) — OpenAI introduces two benchmarks for languages like COBOL and Fortran. GPT-6 Astra averages 87.4% across 20 languages (from 26.8%) and GPT-6.1 Sol jumps on COBOL migration.
- [LLMs Are Making Formal Software Verification Feasible at a Much Larger Scale](https://www.anthropic.com/research/formal-verification) — Anthropic used Claude to write formal proofs that 239 entry points in 123 open-source libraries cannot crash on inputs up to 64 MB, finding long-hidden bugs along the way, with clear caveats on the assumptions.

### AI tech releases

- [DeepSeek DeepInfer](https://github.com/deepseek-ai/DeepInfer) — DeepSeek's open-source (Apache 2.0) production inference framework, originally built on vLLM, with speculative decoding, async scheduling, deterministic sampling and structured outputs for NVIDIA SM100 and Huawei Ascend 950.
- [NVIDIA Run:ai open source](https://github.com/dsx-ai-factory/run-ai) — The repo for Run:ai, now open source: GPU and AI workload orchestration on Kubernetes, including an MCP server for AI assistants and a one-command local Kind setup.
- [Google Cloud Agent Compute Engine](https://cloud.google.com/blog/topics/ai-infrastructure/introducing-agent-compute-engine-and-expanded-agent-governance) — Google announces a hardware-isolated microVM service for agents, the open-source Agent Substrate runtime on GKE, and wider agent governance (gateway, registry, identity, cost controls).
- [NVIDIA Nemotron 3.5 Super VL and Bolt](https://blogs.nvidia.com/blog/nemotron-3-5-super-vl/) — NVIDIA releases an open 120B multimodal model for agents plus two smaller Bolt models for local hardware, all customisable and self-hostable.

### AI news

- [Legora raises $550 million Series E](https://legora.com/newsroom/legora-raises-550-million-series-e-at-8.8-billion-valuation-to-accelerate-growth) — The legal AI company reaches an $8.8B valuation and over $200M ARR and plans global expansion.
- [Kevin Weil announces Warp Sciences](https://x.com/kevinweil/status/2113294657673466060) — The former OpenAI product and science lead introduces Warp Sciences, a startup using AI and robotics to speed up medicine development, backed by a $215M Series A led by Lightspeed.
- [Ex-OpenAI science head Kevin Weil launches startup with $215 million](https://www.bloomberg.com/news/articles/2026-10-22/ex-openai-science-head-kevin-weil-launches-startup-with-215-million) — Per the newsletter, Bloomberg values Warp Sciences at $865M after a Lightspeed-led Series A. (not read: paywall)
- [OpenAI nears funding round at $1.25T valuation led by UAE investors](https://www.cnbc.com/2026/10/22/openai-funding-round-uae-investors.html) — CNBC says OpenAI is close to raising up to $30B, led by UAE investors and Coatue, as a bridge to an IPO that may come in 2027, while also seeking more UAE compute.
- [DeepSeek raises $15 billion](https://www.bloomberg.com/news/articles/2026-10-22/deepseek-raises-15-billion-in-challenge-to-leading-us-labs) — Per the newsletter, Bloomberg reports DeepSeek doubled its funding target to about 100B yuan ahead of a possible IPO. (not read: paywall)
- [Introducing Recursive Flint](https://recursive.com/updates/introducing-recursive-flint) — Recursive releases Flint, a 40B mixture-of-experts coding model with 2.5B active parameters that runs locally, built in under four months by its automated research system; weights are Apache 2.0.
- [OpenAI to acquire Orchestra Bio](https://openai.com/index/openai-to-acquire-orchestra-bio) — OpenAI buys a drug-development coordination platform and folds it into Rosalind, its life sciences models and tools.
- [Nscale and Anthropic in talks for $45 billion cloud deal](https://news.bloomberglaw.com/capital-markets/nscale-anthropic-in-talks-for-45-billion-cloud-computing-deal) — Bloomberg Law reports talks for a second large compute block at Nscale's West Virginia campus.
- [Tenstorrent announces Series E](https://tenstorrent.com/en/newsroom/tenstorrent-announces-series-e) — Tenstorrent closes $1.5B at a $6.2B valuation to deploy Galaxy servers and expand its chip IP licensing.
- [Meta reports third quarter 2026 results](https://www.prnewswire.com/news-releases/meta-reports-third-quarter-2026-results-302915964.html) — Revenue of $64.6B (up 26%), operating income hit by a large legal charge, and a new non-voting Class C stock.
- [SpaceX quarterly filing](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066482/spaceexplorationtechnologi.htm) — SEC filing showing the Super Intelligence segment's Q3 revenue of $7.56B (up 830%) and $16.4B of AI capex.
- [What SpaceX said on its Q3 earnings call](https://www.marketbeat.com/instant-alerts/transcript-what-spacex-spcx-said-on-its-q3-earnings-call-2026-10-20/) — Earnings-call summary covering revenue growth, heavy Q4 capex plans and compute targets.

## Packages and tools

- [DeepInfer](https://github.com/deepseek-ai/DeepInfer) — DeepSeek's open-sourced production inference framework (Apache 2.0) with speculative decoding, MoE expert parallelism and deterministic sampling. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Open-source LLM serving engine that DeepInfer was originally built on. · area: ai-llm
- [NVIDIA Run:ai](https://github.com/dsx-ai-factory/run-ai) — GPU and AI workload orchestration platform for Kubernetes, newly open source, with fair-share scheduling, fractional GPUs and an MCP server. · area: devops-infra
- [Agent Substrate](https://cloud.google.com/blog/topics/ai-infrastructure/introducing-agent-compute-engine-and-expanded-agent-governance) — Google's open-source Kubernetes runtime on GKE for dense, fast-resuming agent execution, announced with Agent Compute Engine. · area: devops-infra
- [Nemotron 3.5 Super VL](https://blogs.nvidia.com/blog/nemotron-3-5-super-vl/) — NVIDIA's open 120B (12B active) multimodal model for enterprise agents, with Bolt edge variants. · area: ai-llm
- [Recursive Flint](https://recursive.com/updates/introducing-recursive-flint) — Open-weight 40B MoE coding model (2.5B active) that runs on laptops. · area: ai-llm
- [LASAGNA](https://arxiv.org/abs/2610.29722) — Open-source framework for controlled RAG pipeline evaluation with swappable stages. · area: ai-llm
- [Rocq](https://rocq-prover.org/) — Proof assistant (formerly Coq) in which Claude wrote the verification proofs. · area: testing

## Worth learning next

- GPU scheduling and fractional GPU allocation on Kubernetes
- Evaluating RAG pipeline changes at production corpus size instead of small test sets
- MicroVM isolation (Firecracker-style) for running agent tool code

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-issue-958-last
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a172c4ddf88e6f5)
