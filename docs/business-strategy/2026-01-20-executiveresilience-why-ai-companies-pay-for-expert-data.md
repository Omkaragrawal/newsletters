---
title: "Why AI companies are paying billions for expert data"
source: "Executive Resilience Insider"
date: 2026-01-20
topic: business-strategy
tags: [ai-industry, ai-training-data, synthetic-data, reinforcement-learning, domain-specific-ai]
link: "https://executiveresilienceinsider.com/p/why-ai-companies-are-paying-billions-for-expert-data"
gmail_thread: "19bdb8c83a07b4ad"
---

## Summary

Mario Peshev argues that the "train the biggest model on the most web data" playbook has hit a ceiling: high-quality public text is largely used up, scaling gains are flattening, and the edge now comes from expert-curated, domain-specific data and interactive training environments. He cites a training-dataset market growing from $2.9B (2024) to a projected $18B (2033), with synthetic data the fastest-growing segment (29.6% CAGR) and Gartner expecting synthetic data to overtake real data by 2030. Five strategies follow: reinforcement learning environments for coding (where compile and test results give clear rewards), physician-validated healthcare data, attorney-reviewed legal data, captured enterprise workflow data (the Anthropic and Snowflake deal, CopilotKit), and RL environments for vertical domains such as energy and Verilog hardware design.

## Key takeaways

- Domains with automatic, objective checks (does the code compile, do tests pass) are where RL environments beat static web data fastest; legal and medical work need expert reviewers to play the role of the test suite.
- Vertical models trained on domain problems can beat much larger general models on that domain: the piece cites Articul8's energy model at 96.9% accuracy versus 71.3% for GPT-OSS-20b, and its Verilog model at 89.2% compilation versus 72 to 73% for general models.
- Companies with proprietary operational data (CRM logs, planning documents, transactions) hold training data nobody can scrape, and can sell synthetic versions without exposing the originals.
- Treat the numbers with care: the post gives no sources, repeats a generic "90 days or lose" urgency line, mixes valuation and revenue figures from different dates, and claims labs "acknowledge" that under 5% of web content is usable without a citation.

## Links

The post has no links; the figures it cites (dataset market size, Gartner's synthetic data forecast, Anthropic revenue and deals, Articul8 benchmarks, Microsoft's AgentInstruct) are given without sources.

## Packages and tools

- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — Framework for building in-app AI copilots and agent UIs on top of an app's own data and actions. · area: ai-llm

## Worth exploring next

- How RL environments for coding agents are built (task sets, sandboxes, test-based rewards) and why labs license them.
- Synthetic data generation for fine-tuning: where it helps, and how model collapse and privacy leakage are avoided.

## Source

- Issue on the web: https://executiveresilienceinsider.com/p/why-ai-companies-are-paying-billions-for-expert-data
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bdb8c83a07b4ad)
