---
title: "Clouded Judgement 3.26.26 - Per Token Pricing"
source: "Clouded Judgement"
date: 2026-03-27
topic: business-strategy
tags: [ai-economics, pricing, saas, inference, gpu]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-32626-per-token"
gmail_thread: "19d2f6a09e4e329b"
---

## Summary

Jamin Ball argues that pricing and packaging is now one of the hardest problems for AI companies, because inference is a large, moving cost of goods that SaaS's 80%+ gross margins used to hide. He expects credit-based pricing, where credits buy tokens across products, to spread. He then makes the case that GPUs will shift from hourly rental to per-token monetisation as workloads move from training to inference, using Jensen Huang's throughput-versus-latency "Pareto frontier" from GTC. The usual weekly SaaS valuation and operating-metric snapshot follows.

## Key takeaways

- In AI products the pricing model is the business model: underprice and every agent action loses money; overprice and a competitor who solved pricing wins.
- Usage or outcome pricing removes the seat cap (number of humans at the customer), so per-account revenue can grow far beyond old SaaS.
- Illustrative maths: a GB300 NVL72 rack (72 GPUs, about $150-300/hour to rent) produces about 4 billion tokens/hour; even at $0.15-0.20 per million tokens that is $600-800/hour, 2-4x the rental value, and far more at $8-15 per million.
- Where you sit on the throughput-latency curve sets your economics: cheap batch tokens at one end, premium low-latency agent tokens at the other, where the pricing power is.
- Token costs keep falling fast (NVIDIA claims Vera Rubin gives 5x Blackwell's inference throughput and 10x cheaper tokens), so a business that needs expensive tokens is on the wrong side of the curve.
- Credits are a useful abstraction: customers buy outcomes, the company manages model mix and token costs internally, like committed cloud spend.
- Weekly snapshot: overall median EV/NTM revenue 3.1x, top-5 median 16.1x, high-growth median 9.7x; median net retention 109%, CAC payback 33 months.

## Links

- [Clouded Judgement 3.6.26 - Get in the Token Path](https://cloudedjudgement.substack.com/p/clouded-judgement-3626-get-in-the) — Ball's earlier post arguing AI's infrastructure winners will tie revenue to token consumption, as Snowflake and Datadog tied theirs to cloud usage; summarised in [this note](2026-03-06-cloudedjudgement-get-in-the-token-path.md).

## Worth exploring next

- How inference serving trades throughput for latency (batching, KV cache, speculative decoding) and why that sets per-token cost.
- Designing credit or usage-based billing for an LLM feature: metering, cost attribution per model, margin guardrails.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-32626-per-token
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2f6a09e4e329b)
