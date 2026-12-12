---
title: "The Pulse: new gig offers devs $150-$250/hour to train AI models"
source: "The Pragmatic Engineer"
date: 2026-12-10
topic: engineering-career
tags: [ai-training, evals, rlhf, contracting]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-new-gig-offers-devs-150-4ee"
gmail_thread: "1a2610f14b140fce"
---

## Summary

Reports that AI data vendors (Mercor, G2i, Turing, micro1, Surge AI and others) are recruiting experienced engineers, especially open-source maintainers, at $150-250 per hour to review coding-agent output and build evals for frontier labs. Engineers doing the work describe the task types, which range from interesting (writing evals and RL environments) to tedious (scoring agent transcripts). It also covers vendor economics and the short-term, unstable nature of these contracts.

## Key takeaways

- Typical tasks: turn a real PR from a codebase you know into an eval that grades agent solutions; score agent responses along a user journey; pick the better of two outputs with a written rationale; build RL environments and benchmarks.
- Writing a good eval means producing a "perfect" reference solution plus a grader that scores varied solutions fairly; reviewers check run logs to avoid tests that are unfair given the prompt.
- Recruiters screen for hands-on agent use (e.g. "describe your coding agent setup and the last time it got something wrong") and value pre-AI open-source contributions or high-bar employers.
- Demand has shifted toward staff-plus engineers; most labs outsource human RLHF to vendors, and datasets are often sold to several labs.
- Contracts last a few months with no stability; some contractors game per-task pay by using LLMs, which hurts data quality.

## Links

### Vendors recruiting engineers

- [Mercor](https://www.mercor.com/) — AI training-data vendor contacting experienced engineers with $150-250 per hour offers to review coding-agent output; estimated at over $2B in annual revenue. (summary from the article)
- [G2i](https://www.g2i.co/) — Developer network that now sells expert coding data and evals to labs; confirmed past $100M in revenue. (summary from the article)
- [Turing](https://www.turing.com/) — Vendor recruiting developers to rate and critique coding-agent output. (summary from the article)
- [micro1](https://www.micro1.ai/) — Vendor offering hourly work reviewing AI-written code. (summary from the article)
- [Scale AI's Outlier](https://scale.com/blog/new-era-outlier) — Scale AI's post on Outlier, its platform for paying domain experts to produce and grade AI training data, listed among the vendors reaching out. (summary from the article)
- [DataAnnotation](https://www.dataannotation.tech/) — Another vendor named among those offering AI training work. (summary from the article)
- [Surge AI](https://surgehq.ai/) — Data vendor for frontier labs, with 2025 revenue estimated at about $1.4B. (summary from the article)
- [Snorkel](https://snorkel.ai/) — Data-development company also listed among the employers reaching out. (summary from the article)
- [Handshake](https://joinhandshake.com/) — Career network turned AI-data vendor, estimated at over $1B in annual revenue. (summary from the article)

### Market and revenue sources

- [Contrary Research: Surge AI](https://research.contrary.com/company/surge-ai) — A research profile of bootstrapped Surge AI, which supplies expert-labelled data, evals and RL environments to frontier labs; it covers revenue, competitors such as Scale AI, Mercor, Handshake, Turing and micro1, and risks like customer concentration and labs building in-house.
- [micro1 reaches $500M gross run rate](https://techcrunch.com/2026/08/20/ai-data-startup-micro1-reaches-500m-gross-run-rate-amid-ai-training-boom/) — TechCrunch reports micro1 grew its gross revenue run rate from $100M to $500M in eight months, keeping roughly 60-70% as net, while still trailing Mercor and Handshake.
- [Inside the AI training data market with Gabe Greenberg of G2i (Latent Space)](https://latent.space/p/inside_the_ai_training_data_market_gabe_greenberg_g2i/) — A podcast interview with G2i's founder on how frontier labs buy training data: exclusive versus shared datasets, pilots that grow into big contracts, when labs bring data work in-house, and tasks designed by senior engineers and scored by verifiers.

## Worth learning next

- How to design code evals and graders for AI agents (reference solutions, hidden tests, rubric scoring).
- RLHF and RL-environment basics, to understand how coding models are trained.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-new-gig-offers-devs-150-4ee
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2610f14b140fce)
