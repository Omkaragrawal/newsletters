---
title: "Who Actually Builds AI Image Models (and Who Builds on Top)"
source: "Daily Dose of Data Science"
date: 2026-04-29
topic: ai-engineering
tags: [image-generation, ai-industry, model-selection, llm-as-judge]
link: "https://blog.dailydoseofds.com/p/who-actually-builds-ai-image-models"
gmail_thread: "19dd5f7a3ef19e08"
---

## Summary

Maps the AI image-generation market into four layers based on one question: does the company own a foundation model trained from scratch? Only about a dozen companies do, a number that has barely changed since early 2024 even as image products multiplied. The layers are model-first labs with consumer apps, model-only labs that ship open weights or APIs, product-first companies that later trained their own models, and orchestrators that route to others' models; Adobe Firefly is a hybrid of builder and orchestrator. The issue opens with a sponsor note on distilling small, domain-specific judge models to replace LLM-as-a-judge.

## Key takeaways

- Which layer your image API provider sits on decides per-image cost, latency, whether you can fine-tune, and how exposed you are to someone else's roadmap.
- Training a frontier image model takes 800M+ image-text pairs, thousands of GPU-hours and months of research iteration, which is why most teams call an API.
- Owning the model gives control of cost, latency, differentiation and independence; without it you compete on UX, curation or price as a "tenant".
- Product companies (design, e-commerce, photo editing) increasingly train their own models once quality, cost and differentiation matter enough.
- A small specialised judge model, trained on synthetic adversarial agent interactions, can act as both evaluator and runtime guardrail; the sponsor reports about 8x faster inference and about half the evaluation errors of a large LLM judge (vendor claim).

## Worth learning next

- Compare image-generation APIs by cost per image, latency and fine-tuning support before wiring one into a backend.
- Read about distilling small evaluator/guardrail models as a cheaper alternative to LLM-as-a-judge in agent pipelines.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/who-actually-builds-ai-image-models
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd5f7a3ef19e08)
