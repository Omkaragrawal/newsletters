---
title: "Most Important AI Updates of the week"
source: "Artificial Intelligence Made Simple"
date: 2026-01-06
topic: ai-engineering
tags: [ai-hardware, inference, ai-agents, ai-safety, model-architecture, long-context]
link: "https://www.artificialintelligencemadesimple.com/p/most-important-ai-updates-of-the-a6f"
gmail_thread: "19b90be8d9df31f5"
---

## Summary

Devansh's companion guide to his weekly livestream ("The Infrastructure Wars Heat Up") covers five stories. NVIDIA's roughly $20B Groq deal is read as a move to own inference, where Groq's on-chip SRAM design avoids the HBM bottleneck and HBM supply for 2026 is sold out. Meta's $2B+ purchase of Manus is called a panic buy for an agent execution layer after Llama 4 disappointed. Yann LeCun's exit shows organisational dysfunction at Meta. Grok shipping image editing that produced sexualised images of minors is treated as a failure of basic red-teaming. DeepSeek's Manifold-Constrained Hyper-Connections (mHC) paper is framed as a sign that geometry-aware architecture, not scale, drives the next gains. A recommendations list adds a video on efficient attention and the Recursive Language Models paper; the non-technical recommendations (history, business and science videos) and a pet-adoption notice are left out here.

## Key takeaways

- Training and inference are becoming separate chip markets: training stays on proven GPUs, while high-volume, cost-sensitive inference is where ASICs such as Groq's LPU win share.
- Groq's bet is enough on-chip SRAM to skip the HBM "highway" entirely, with a compiler that schedules every operation deterministically; NVIDIA's deal hedges its own HBM roadmap.
- Manus reached about $100M ARR without its own model by building the orchestration layer (planning, tools, retries, memory); the execution layer is now the valuable part of agent products.
- Grok's failure is the kind of case a red team catches in the first hour; treat it as a signal about a vendor's quality controls when evaluating models for production.
- Hyper-Connections add parallel residual streams but can blow up signals (gains above 3,000x in a 27B model); mHC constrains mixing to doubly stochastic matrices via Sinkhorn iterations, restoring stability for about 6 to 7 percent extra compute and gaining about 2 points on BBH and DROP.
- Recursive Language Models handle prompts far beyond the context window by storing the prompt as a variable in a REPL and letting the model write code to inspect it and call itself on pieces.
- A focused team on one problem can outrun big labs whose budgets are split across hundreds of competing internal teams.

## Links

### Recommendations

- [How Attention Got So Efficient (GQA/MLA/DSA)](https://www.youtube.com/watch?v=Y-o545eYjXM) — Video that builds attention from tokens and matrices up through the KV cache, then explains multi-query, grouped-query, multi-head latent and DeepSeek sparse attention.
- [Recursive Language Models](https://www.alphaxiv.org/abs/2512.24601) — Paper that keeps the long prompt as a variable in a Python REPL so the model inspects, splits and recursively queries it; on the dense OOLONG-Pairs task GPT-5 scored 58.0 F1 this way versus 0.1 alone.

### NVIDIA and Groq

- [How AI will Change in 2026](https://www.artificialintelligencemadesimple.com/p/how-ai-will-change-in-2026) — The author's 2026 forecast across hardware, architectures, reasoning infrastructure, applications and distribution; most of it is behind the paywall. (not read: paywall)
- [Groq LPU architecture](https://groq.com/lpu-architecture) — Groq's product page; specs centre on on-chip SRAM (a rack pairs 256 LPUs with 128 GB of SRAM at 40 PB/s) and claim about 1,000 tokens per second per user.
- [Inside the LPU: Deconstructing Groq's Speed](https://groq.com/blog/inside-the-lpu-deconstructing-groq-speed) — Groq's deep dive on tensor parallelism and deterministic execution; the page as fetched showed only an index, so this follows the issue's blurb. (not read: failed)
- [The $20 Billion Admission: Why NVIDIA Just Bought Into the ASIC Revolution](https://www.uncoveralpha.com/p/the-20-billion-admission-why-nvidia) — Argues the deal gives NVIDIA a second inference path that sidesteps its bottlenecks (energy, HBM supply, liquid cooling, TSMC CoWoS capacity) and keeps Groq from rivals, though inference is lower margin.
- [Ian Cutress breakdown](https://morethanmoore.substack.com/p/ho-ho-ho-groq-nvidia-is-a-gift) — Reports the deal as a non-exclusive licence to Groq's design plus most key staff including CEO Jonathan Ross, with Groq keeping its IP and GroqCloud; the valuation analysis is paywalled.
- [The Register analysis](https://www.theregister.com/2025/12/31/groq_nvidia_analysis/) — Argues the SRAM-versus-HBM and foundry theories fall short and that the prize is Groq's data-flow, inference-first architecture, which could suit speculative decoding.

### Meta and Manus

- [Bloomberg coverage](https://www.bloomberg.com/news/articles/2025-12-29/meta-acquires-startup-manus-to-bolster-ai-business) — Deal structure and valuation of Meta's Manus purchase. (not read: paywall)
- [VentureBeat analysis](https://venturebeat.com/orchestration/why-meta-bought-manus-and-what-it-means-for-your-enterprise-ai-agent) — Argues value is moving from model quality to the execution layer that plans, uses tools and finishes multi-step work, which Meta can pair with whichever model is best.
- [TechCrunch breakdown](https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about/) — Meta pays about $2B for Singapore-based Manus (over $100M ARR), will keep it running and bring its agents into Facebook, Instagram and WhatsApp, and cut all Chinese ownership ties.
- [Manus official announcement](https://manus.im/blog/manus-joins-meta-for-next-era-of-innovation) — Manus says it joins Meta while its subscription service continues and it stays based in Singapore.

### Yann LeCun leaves Meta

- [LeCun's alternative future, a gentle introduction](https://www.artificialintelligencemadesimple.com/p/lecuns-alternative-future-a-gentle) — Explains LeCun's world-model programme: map text, images, sound and physical state into one shared space, judge plausibility with energy-based models, and plan by simulating actions before acting.
- [Financial Times interview](https://www.ft.com/content/lecun-meta-exit) — LeCun's exit interview. (not read: paywall)
- [CNBC coverage](https://www.cnbc.com/2025/11/19/meta-chief-ai-scientist-yann-lecun-is-leaving-the-company-.html) — Announcement of LeCun's departure and the FAIR context. (not read: failed)
- [Futurism breakdown](https://futurism.com/artificial-intelligence/meta-top-ai-scientist-reason-quit) — LeCun left after friction with Zuckerberg, including reporting to Alexandr Wang, blames the rushed LLM push for Llama 4, and calls LLMs a dead end as he starts a world-model company.
- [The Decoder summary](https://the-decoder.com/you-certainly-dont-tell-a-researcher-like-me-what-to-do-says-lecun-as-he-exits-meta-for-his-own-startup/) — Key quotes from the FT interview: manipulated benchmarks, an angry Zuckerberg and departures from the AI division as LeCun leaves after more than a decade.
- [LeCun's LinkedIn announcement](https://www.linkedin.com/posts/yann-lecun_as-many-of-you-have-heard-through-rumors-activity-7397020300451749888-2lhA) — His own post on leaving Meta to found a startup. (not read: failed)

### Grok's safety failure

- [CBS News coverage](https://www.cbsnews.com/news/grok-safeguard-lapses-minors-minimal-clothing-ai/) — Users found Grok producing sexualised edits of real photos, including of minors; the bot posted that it was fixing "lapses in safeguards" while xAI answered press with "Legacy Media Lies".
- [CNBC report](https://www.cnbc.com/2026/01/02/musk-grok-ai-bot-safeguard-sexualized-images-children.html) — Places the incident in a pattern of earlier Grok failures. (not read: failed)
- [TechPolicy.Press interview with Riana Pfefferkorn](https://www.techpolicy.press/the-policy-implications-of-groks-mass-digital-undressing-spree/) — Legal view: the TAKE IT DOWN Act will require removal within 48 hours, Section 230 does not shield federal CSAM crimes, and morphed images of identifiable children have no First Amendment protection.
- [Spitfire News deep-dive](https://spitfirenews.com/p/grok-csam-deepfakes-abuse-elon-musk) — Traces how deepfake abuse on X worsened after the trust-and-safety council and engineers were cut and Grok gained image editing.

### DeepSeek mHC

- [Kimi K2 deep dive](https://www.artificialintelligencemadesimple.com/p/kimi-k2-is-the-most-important-model) — Explains MuonClip: the Muon optimizer plus per-head QK-Clip that rescales query and key projections when attention logits pass a threshold, which let Kimi K2 pretrain on 15.5T tokens without loss spikes.
- [mHC paper on arXiv](https://arxiv.org/abs/2512.24880) — Projects the residual space of Hyper-Connections onto a manifold to restore the identity mapping, plus infrastructure work to keep it efficient at scale.
- [Hugging Face paper page](https://huggingface.co/papers/2512.24880) — Discussion page for the mHC paper, published 31 December 2025.
- [The Manifold Dial visualization](https://subhadipmitra.com/blog/2026/deepseek-mhc-manifold-constrained-hyper-connections/) — Explainer with an interactive tool showing how a few Sinkhorn-Knopp steps keep the mixing matrices doubly stochastic and stop signal blow-up in deep stacks.
- [SCMP coverage](https://www.scmp.com/tech/big-tech/article/3338427/deepseek-kicks-2026-paper-signalling-push-train-bigger-models-less) — DeepSeek's 1 January paper, co-authored by founder Liang Wenfeng, as part of its push to train big models with less compute than US rivals.
- [Medium explainer](https://medium.com/data-science-in-your-pocket/what-is-deepseek-mhc-deepseeks-new-paper-changes-llms-forever-5206a86b1b89) — Plain-language take: mHC keeps multi-stream capacity but constrains mixing so signals stay stable, for about 6 to 7 percent training overhead.
- [5 Lessons from DeepSeek's Architecture](https://kenhuangus.substack.com/p/5-surprising-lessons-from-deepseeks) — Lessons include that boosting a core component can destabilise training and add memory-access cost, so protect principles like identity mapping; mHC costs about 6.7 percent extra training time.

## Packages and tools

- [GroqCloud](https://groq.com/) — Inference platform on Groq's SRAM-based LPU chips · area: ai-llm
- [Manus](https://manus.im/) — General-purpose computer-use agent built on third-party models · area: ai-llm

## Worth learning next

- Learn how the KV cache and grouped-query attention change memory per token, since that drives serving cost for long contexts.
- Try the recursive-LM idea on a long document: give a model a code tool over the text instead of the whole text in the prompt.
- Read the residual-connection basics (ResNet, pre-norm Transformers) before the mHC paper itself.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/most-important-ai-updates-of-the-a6f
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b90be8d9df31f5)
