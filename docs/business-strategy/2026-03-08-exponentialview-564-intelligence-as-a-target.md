---
title: "Exponential View #564: Intelligence as a target; the future of knowledge; AI, productivity & economy; CO2 armor…"
source: "Exponential View"
date: 2026-03-08
topic: business-strategy
tags: [ai-industry, geopolitics, productivity, ai-infrastructure]
link: "https://www.exponentialview.co/p/ev-564"
gmail_thread: "19ccb5044387e594"
---

## Summary

Azeem Azhar's Sunday edition opens with drone strikes on three AWS data centres in the UAE and Bahrain, which he reads as a sign that AI infrastructure is now a strategic target and that the AI stack is dangerously concentrated (his estimate: a Herfindahl-Hirschman Index of 0.59 for AI chips, against 0.25 for "highly concentrated"). He covers a possible US regime of tiered oversight for big Nvidia clusters, and compute scarcity in China as Qwen's tech lead departs. He then pushes back on an Acemoglu paper warning that AI will hollow out the public knowledge commons, pointing to AI translating dense research and helping Donald Knuth crack an open combinatorics problem. A third section argues 2025's US productivity jump reflects only the chatbot phase, before agents. Short items follow: GPT-5.4, LLM de-anonymisation, Paul Graham's "Brand Age", PJM power prices, AI-detector reliability, a rare-disease diagnosis agent and ants that turn CO2 into armour.

## Key takeaways

- The AI supply chain runs through a few fabs, clouds and one dominant chipmaker, so physical attacks and export rules on that stack are now geopolitical levers; for engineers, region-level failure is a real scenario (AWS told customers to move Middle East workloads to other regions).
- The proposed US tiers: licences for small deployments, government-to-government assurances for clusters up to about 100,000 chips, and possible inspections near 200,000.
- Compute scarcity forces a choice between serving users today and training the next frontier model; Qwen's former lead said serving likely eats most of China's capacity.
- Knowledge-commons risk: when engineers fix bugs privately with AI instead of on public forums like Stack Overflow, the shared trail others learn from thins out. Azhar counters that AI also makes locked-up expert knowledge far more accessible.
- US productivity grew about 2.8% (Q4 to Q4) in 2025, roughly double the prior decade; micro studies show gains of 14% in customer service, 26% for developers and about 25% for consultants on AI-suited tasks, and these predate agents.
- Goldman Sachs found AI added roughly nothing to 2025 GDP and 80% of firms report no gains; Azhar argues institutions are the wrong unit, since individuals with no compliance overhead and a compounding agent setup are already further ahead.
- LLM agents can re-identify pseudonymous accounts at scale (up to 68% recall at 90% precision), so pseudonymity alone is weak privacy.

## Links

### Intelligence as a target

- [Drones attack several AWS Middle East region data centers (Tom's Hardware)](https://www.tomshardware.com/networking/drones-attack-several-aws-middle-east-region-data-centers-amid-iran-war-leading-to-outages-service-health-been-disrupted-after-power-cut-due-to-fire-risk) — Strikes on 1 March 2026 hit AWS facilities in the UAE and Bahrain, disrupting dozens of services; AWS said two UAE sites were hit directly and advised customers to migrate Middle East workloads.
- [US reportedly mulls tiered AI chip export rules (TrendForce)](https://www.trendforce.com/news/2026/03/06/news-u-s-reportedly-mulls-tiered-ai-chip-export-rules-200k-units-need-investment-government-assurances/) — Draft rules could require foreign governments to invest in US AI data centres or give security assurances for shipments of 200,000+ chips, with licences possibly needed even below 1,000 units; Commerce confirmed it is evaluating new rules.
- [Alibaba's Qwen tech lead steps down after major AI push (TechCrunch)](https://techcrunch.com/2026/03/03/alibabas-qwen-tech-lead-steps-down-after-major-ai-push/) — Junyang Lin announced his exit a day after the Qwen 3.5 small open-weight models shipped; neither he nor Alibaba gave reasons.

### The uncommon commons

- [AI, Human Cognition and Knowledge Collapse (NBER, Acemoglu, Kong, Ozdaglar)](https://www.nber.org/papers/w34910) — Model in which agentic AI improves decisions short term but, by replacing the human effort that builds shared general knowledge, can erode it until it collapses; welfare peaks at intermediate AI accuracy, and better aggregation of general knowledge always helps.
- [Claude's Cycles (Donald Knuth)](https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf) — Knuth's write-up of decomposing a particular digraph on m³ vertices into three Hamiltonian cycles: Claude Opus 4.6 found a construction for all odd m after about 31 guided explorations, Knuth proved it, and the even case was later resolved with other models and collaborators.

### AI, productivity and the economy

- [AI productivity liftoff (Fortune)](https://fortune.com/2026/02/15/ai-productivity-liftoff-doubling-2025-jobs-report-transition-harvest-phase-j-curve/) — Erik Brynjolfsson estimates 2025 US productivity growth near 2.7%, about twice the past decade's average, and says the economy is entering a "harvest phase", while cautioning that more periods are needed to confirm a trend.
- [What is the impact of AI on productivity? (Alex Imas)](https://aleximas.substack.com/p/what-is-the-impact-of-ai-on-productivity) — Round-up of micro studies finding gains from modest to 50%+, often largest for less experienced workers, with aggregate data lagging because of workflow bottlenecks and uneven adoption.
- [Labor market impacts of AI (Anthropic)](https://www.anthropic.com/research/labor-market-impacts) — Introduces "observed exposure", combining theoretical LLM capability with real Claude usage; finds no systematic rise in unemployment for exposed workers since late 2022, but a tentative slowdown in hiring 22–25-year-olds into those jobs.
- [Services: The New Software (Sequoia, Julien Bek)](https://sequoiacap.com/article/services-the-new-software) — Argues the next trillion-dollar company will sell finished work as an "autopilot" rather than a tool, starting with outsourced, intelligence-heavy work such as accounting and legal drafting.

### Other morsels

- [Garry Tan rebuilt his 2008 startup in 90 hours (OfficeChai)](https://officechai.com/ai/yc-ceo-garry-tan-says-he-recreated-his-2008-startup-in-90-hours-using-ai) — YC's CEO says he rebuilt Posterous as a roughly 70,000-line codebase in about 90 hours using Claude Code and Codex.
- [Large-scale online deanonymization with LLMs (arXiv)](https://arxiv.org/abs/2602.16800) — An agent pipeline (extract identifying features, embed, match, verify) re-identified pseudonymous users with up to 68% recall at 90% precision, where the best non-LLM baseline got near zero.
- [OpenAI launches GPT-5.4 (TechCrunch)](https://techcrunch.com/2026/03/05/openai-launches-gpt-5-4-with-pro-and-thinking-versions) — Standard, Thinking and Pro versions; API context up to 1M tokens, a Tool Search system for tool calling, and 33% fewer claim-level errors than GPT-5.2.
- [The Brand Age (Paul Graham)](https://paulgraham.com/brandage.html) — Uses Swiss watchmakers after the quartz crisis to argue that when technology commoditises performance, firms sell status, and that branding (which needs distinctiveness) fights good design (which converges on right answers).
- [Carbon dioxide sequestration into biomineral armor by ants (bioRxiv)](https://www.biorxiv.org/content/10.64898/2026.01.21.700952.full.pdf) — Fungus-farming Sericomyrmex ants turn atmospheric CO2 into a hard, magnesium-rich dolomite coating on their exoskeletons without bacterial help, confirmed with isotope labelling.
- [Are AI datacenters increasing electric bills? (SemiAnalysis)](https://newsletter.semianalysis.com/p/are-ai-datacenters-increasing-electric) — Blames rising bills in PJM's 13-state grid mainly on its forecast-driven capacity-market design, noting Texas's energy-only ERCOT market stayed stable despite similar AI growth.
- [These tools say they can spot AI fakes. Do they really work? (NYT via The Star)](https://www.thestar.com.my/tech/tech-news/2026/03/10/these-tools-say-they-can-spot-ai-fakes-do-they-really-work) — Over a thousand checks across a dozen-plus detectors: they catch basic fakes but struggle with complex images, video and edited real photos, so results need corroborating evidence.
- [An agentic system for rare disease diagnosis with traceable reasoning (DeepRare)](https://pubmed.ncbi.nlm.nih.gov/41708847/) — LLM agent using 40+ tools and nine datasets over 2,919 diseases; 57% Recall@1 on phenotype-based tasks (about 24 points above the next method) and 69% on multimodal cases versus Exomiser's 56%.

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent, one of the two tools Garry Tan used to rebuild Posterous · area: ai-llm
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, the other tool in Tan's rebuild · area: ai-llm
- [DeepRare](https://github.com/magic-ai4med/DeepRare) — Open-source agentic rare-disease diagnosis system with traceable reasoning · area: ai-llm

## Worth exploring next

- Multi-region failover on AWS: what a region-level outage means for stateful services, Kafka clusters and RDS.
- Market concentration measures (HHI) and how supply-chain concentration shows up in cloud and GPU pricing.
- Privacy threat models after LLM de-anonymisation: what logs, writing style and metadata reveal.

## Source

- Issue on the web: https://www.exponentialview.co/p/ev-564
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ccb5044387e594)
