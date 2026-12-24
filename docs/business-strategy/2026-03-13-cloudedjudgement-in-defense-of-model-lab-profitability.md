---
title: "Clouded Judgement 3.13.26 - In Defense of Model Lab Profitability"
source: "Clouded Judgement"
date: 2026-03-13
topic: business-strategy
tags: [ai-economics, unit-economics, ai-industry, valuation, saas]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-31326-in-defense"
gmail_thread: "19ce751470b354d8"
---

## Summary

Jamin Ball (Altimeter, an investor in OpenAI and Anthropic) argues that the big model labs will become very profitable and takes on the three bear arguments in turn: gross margins, training costs and retention. He compares the labs with cloud infrastructure companies such as Snowflake, Confluent and MongoDB, which all started with negative gross margins and scaled to 60-70%, and recasts training spend as a "training payback period" similar to CAC payback. On retention he argues that enterprise switching costs build up around fine-tunes, evals, prompts and platform features, and that a three-player oligopoly (OpenAI, Anthropic, Google) behaves like the hyperscalers. The usual weekly table of public SaaS multiples and operating metrics follows.

## Key takeaways

- Infra companies start with negative gross margins because they buy cloud capacity near list price, run clusters at 10-20% utilisation, carry fixed costs per region and ship unoptimised architectures; scale fixes all four. Labs show the same curve (Anthropic reportedly went from -94% gross margin in 2024 to a ~40% target in 2025) through serving efficiency such as prompt caching and better GPU utilisation.
- Measure training as "training payback": months of gross profit needed to repay a model's fully loaded training cost. The real test is whether a model pays back before the next one ships.
- Three reasons payback holds: models have long commercial lives and slide down to cheaper tiers rather than vanish; revenue roughly doubles yearly while training cost rises 3-5x per generation, so payback can shrink (6 months on $1B revenue versus a 4x costlier model on $3B); and cost per unit of capability falls with better data and architectures.
- CAC payback rule of thumb: under 12 months is excellent, 12-24 good, 24-36 OK, over 36 risky; companies under 24 months have tended to become strongly FCF-positive.
- Lock-in comes from the platform, not the model: fine-tunes on private data, eval suites tuned to one model's quirks, months of prompt iteration, committed-spend contracts, and provider-specific memory, agents and tools. Migrating starts to look like leaving a cloud provider.
- The canary for the thesis: teams prototyping on a frontier lab model and then moving large deployments to a cheaper open-source model.
- Weekly SaaS comps: overall median 3.3x EV/NTM revenue, top-5 median 18.2x; high-growth median 10.8x; median gross margin 75%, FCF margin 20%, net retention 109%, CAC payback 34 months.

## Links

- [Clark Tang's analysis of inference margins (X)](https://x.com/_clarktang/status/2028315852974727448) — Altimeter partner's post arguing the marginal inference call is already gross-margin profitable. (not read: failed)
- [Clouded Judgement 9.27.24 - The Foundation of Foundation Models](https://cloudedjudgement.substack.com/p/clouded-judgement-92724-the-foundation) — Ball's earlier post comparing foundation models to S3 and EC2: despite price cuts of roughly 97% and 90%, the hyperscalers built high-margin businesses by expanding into hundreds of products, and he expects AI model prices and product breadth to follow.

## Worth exploring next

- Unit economics of LLM serving: what drives cost per token (batching, KV-cache reuse, prompt caching, GPU utilisation) and how it shows up in gross margin.
- Designing for portability between model providers (eval suites, prompt abstraction, gateways) versus accepting platform lock-in.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-31326-in-defense
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ce751470b354d8)
