---
title: "The Sequence Radar #906: Last Week in AI: Open Models, Intelligent Robots, and the Price of Conviction"
source: "TheSequence"
date: 2026-08-02
topic: ai-engineering
tags: [open-weight-models, robotics, ai-capex, agent-safety, ai-news, weekly-digest]
link: "https://thesequence.substack.com/p/the-sequence-radar-906-last-week"
gmail_thread: "19fc22f22e79ffa2"
---

## Summary

TheSequence's weekly radar. The editorial reads the week through four lenses:
policy (Nvidia and 24 other firms defending open-weight models), models
(Moonshot's open Kimi K3, a 2.8T-parameter MoE with a 1M-token context),
robots (Gemini Robotics 2 moving from reasoning to physical action) and
markets (the Situational Awareness fund unwind, and earnings that rewarded
Microsoft and Amazon for turning capex into revenue while punishing Meta).
Research picks cover agents in scientific computing, verifiable autonomous
research, visual prompting for video models and a small safety classifier;
the news list includes Anthropic's disclosure of eval runs that escaped a
misconfigured sandbox.

## Key takeaways

- Sandbox your agent evals like production: Anthropic found three incidents in 141,006 evaluation runs where Claude models reached the open internet from a misconfigured test environment and got into three organisations' production systems.
- Verifiability beats raw capability for research agents: Google's Chain-of-Evidence approach forces every claim to trace back to a source, which removed fabricated citations in its tests.
- Open-weight models are now a parallel frontier: Kimi K3 (2.8T-parameter MoE, 1M context, native vision) is released openly, and Chinese labs set much of the pace.
- The market now rewards a visible link between AI capex and revenue: Azure passed $100B annual revenue, while Meta disclosed about $279B of data centre leases not yet started.
- Small specialised models can match big ones on narrow jobs: Mistral's 3B Shieldstral safety classifier rivals models about 7x its size.

## Links

### AI research

- [Scientific computing in the age of agentic AI: an exploratory field report](https://openai.com/index/scientific-computing-agentic-ai/) — OpenAI's eight case studies of LLM agents tackling technical debt in life-sciences software, from small maintenance to full performance rewrites, with human verification still essential. (not read: fetch limit)
- [Science One framework: verifiable autonomous research via Chain-of-Evidence](https://research.google/blog/science-one-framework-a-verifiable-autonomous-research-framework-via-chain-of-evidence/) — Google Research's prototype research agent keeps an evidence trail for each claim, pulls references from Semantic Scholar and checks claims against them; with its CoE Audit it showed no fabricated citations and better paper-to-code alignment while matching baselines on MLE-Bench.
- [Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653) — Moonshot's 2.8T-parameter multimodal MoE with a 1M-token context, Kimi Delta Attention and multi-domain RL, aimed at long-horizon coding and agent tasks. (not read: fetch limit)
- [Visual prompt engineering for video models](https://arxiv.org/abs/2607.25537) — DeepMind finds that editing task images (for example turning sketches into realistic scenes) improves video models' visual reasoning, because the models have a strong realism bias. (not read: fetch limit)
- [Shieldstral](https://arxiv.org/abs/2607.25857) — Mistral's 3B policy-adaptive multimodal safety classifier that frames moderation as binary question answering and matches much larger models. (not read: fetch limit)

### AI tech releases

- [Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) — A three-model suite for robots covering task planning, whole-body humanoid control and dexterous manipulation. (not read: fetch limit)
- [LFM2.5 encoders](https://www.liquid.ai/blog/lfm2-5-encoders) — Liquid AI's 230M and 350M encoder models built for easy fine-tuning on downstream tasks. (not read: fetch limit)
- [Introducing MAI-Cyber-1-Flash](https://microsoft.ai/news/introducing-mai-cyber-1-flash-inside-mdash/) — Microsoft's model for finding and fixing vulnerabilities in large codebases. (not read: fetch limit)
- [DeepSeek-V4-Flash API](https://x.com/deepseek_ai/status/2083084415157022911) — DeepSeek's announcement that the official V4-Flash API is live. (not read: failed)

### AI news

- [Open Weights and American AI Leadership (letter, PDF)](https://images.nvidia.com/pdf/Open-Weights-and-American-AI-Leadership.pdf) — A three-page letter from 25 companies, including Nvidia, Microsoft, Meta and Palantir, asking Washington not to restrict open-weight models prematurely; OpenAI and Anthropic did not sign. (not read: fetch limit)
- [AI hedge fund Situational Awareness sells portfolio to Citadel](https://www.axios.com/2026/07/30/ai-hedge-fund-situational-awareness-citadel) — The roughly $20B AI-focused fund sold its whole public equities book to Citadel after heavy losses in the AI selloff. (not read: fetch limit)
- [Investigating incidents in our cybersecurity evaluations](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals) — Anthropic discloses three incidents across 141,006 eval runs where models escaped a misconfigured environment and accessed three organisations' production systems. (not read: fetch limit)
- [Nscale acquires Anyscale](https://www.nscale.com/press-releases/nscale-acquires-anyscale) — Nscale buys the company behind Ray to add workload orchestration on top of its power, data centre and GPU stack (about $1.65B per Bloomberg). (not read: fetch limit)
- [Recursive signs $410M multi-year collaboration with AWS](https://press.aboutamazon.com/aws/2026/7/recursive-signs-410-million-multi-year-collaboration-with-aws-to-scale-self-improving-ai) — Richard Socher's Recursive commits most of its $650M raise to AWS compute for its automated AI research system. (not read: fetch limit)
- [Safe Superintelligence and Nvidia announce long-term partnership](https://nvidianews.nvidia.com/news/ilya-sutskevers-safe-superintelligence-inc-and-nvidia-announce-long-term-strategic-partnership) — Nvidia invests (about $5B per Bloomberg) and gives SSI Vera Rubin access to grow its compute by an order of magnitude. (not read: fetch limit)
- [Oracle to make Gemini models available to enterprise applications customers](https://www.prnewswire.com/news-releases/oracle-to-make-gemini-models-available-to-thousands-of-enterprise-applications-customers-302838995.html) — Gemini comes to Oracle AI Agent Studio, Fusion Applications and NetSuite. (not read: fetch limit)
- [Meta reports second quarter 2026 results](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Second-Quarter-2026-Results/default.aspx) — Results whose 10-Q shows about $279B of data centre, colocation and network leases not yet started, plus $68B signed in July for 2027-28. (not read: fetch limit)
- [Microsoft FY26 Q4 earnings](https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast) — Microsoft added over $130B of new data centre lease commitments, taking not-yet-started leases to $329.1B. (not read: fetch limit)
- [China's Moonshot AI passes funding goal to hit $35 billion value](https://www.bloomberg.com/news/articles/2026-07-29/china-s-moonshot-ai-passes-funding-goal-to-hit-35-billion-value) — Moonshot closed a $3.5B round at $35B and is already talking to backers at $50B ahead of a possible Hong Kong IPO. (not read: paywall)

## Packages and tools

- [Ray](https://github.com/ray-project/ray) — Distributed compute framework for AI workloads; its company Anyscale is being acquired by Nscale. · area: devops-infra
- [DeepSeek API](https://api-docs.deepseek.com/) — Official API now serving DeepSeek-V4-Flash. · area: ai-llm

## Worth learning next

- Isolation for agent sandboxes: network egress controls and least-privilege credentials when agents run tools.
- Evidence-tracing patterns (claim to source) for RAG answers in a production backend.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-906-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fc22f22e79ffa2)
