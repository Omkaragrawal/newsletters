---
title: "Electromagnetism Secretly Runs the World"
source: "Not Boring"
date: 2026-03-24
topic: business-strategy
tags: [ai-industry, hardware, foundation-models, startups, deep-tech]
link: "https://www.notboring.co/p/electromagnetism-secretly-runs-the"
gmail_thread: "19d1fee5b4db5e9e"
---

## Summary

A guest essay co-written with Pratap Ranade, CEO of Arena Physica, which is rebranding with a mission of "electromagnetic superintelligence". It explains why electromagnetic (EM) and RF hardware design is so hard: at radio wavelengths every part of a device interacts with every other, Maxwell's equations are slow to simulate, and only a handful of experts can intuit which geometries produce which fields. Arena's bet is a "Large Field Model" that predicts EM behaviour fast enough to drive an AlphaGo-style generate-and-evaluate design loop, trained on data from its own "Data Factory" of synthetic, expert-seeded and fabricated designs. The business model is unusual: publish the model and sell engineering services, platform access and research partnerships, aiming for cheaper phased arrays for drones, satellites and data-centre interconnects.

## Key takeaways

- Fast, roughly right beats slow and exact for search: a model that only ranks candidate shapes relative to each other lets you explore far more of the design space, then spend slow precise simulation on the few best candidates.
- This is Jason Wei's "verifier's law" in action: tasks that are cheap to verify get automated, so making verification fast (a learned simulator) is what opens a domain to generative AI.
- Why there's no "ARM for analog": digital chips are self-contained and reusable, but an RF design depends on its whole enclosure, so every system needs custom design; that turns RF into a services business bottlenecked by rare experts.
- Unlike LLMs, there is no internet of EM data, so the moat is the data pipeline: synthetic designs, expert seed designs procedurally amplified, and real fabrication measurements fed back into training.
- The authors claim their model beats frontier LLMs at predicting RF behaviour, with weighted mean absolute error under 1 dB on a range engineers care about of about 20-30 dB.
- Electronics keep eating hardware cost: from 5% of a car's cost in 1970 to 40% by 2020 (about 50% expected by 2030), and about 35% of an F-35's cost.
- They see LLMs as the interface layer ("the diplomat") over specialised foundation models for physics, biology and materials, with most of the work happening model-to-model.

## Links

- [World Models (Not Boring, with Pim de Witte)](https://www.notboring.co/p/world-models) — Last week's companion essay on world models, the first part of this two-part series on non-LLM models with superhuman abilities. (not read: fetch limit)

## Worth exploring next

- Learned surrogate models for slow simulations (physics-informed ML) and how they're validated.
- The generator-evaluator loop as a general pattern for AI agents and evals.

## Source

- Issue on the web: https://www.notboring.co/p/electromagnetism-secretly-runs-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d1fee5b4db5e9e)
