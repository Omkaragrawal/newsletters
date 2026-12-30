---
title: "How Meta's Andromeda Evaluates More Than a Billion Ads per Second"
source: "ByteByteGo"
date: 2026-12-28
topic: system-design
tags: [recommendation-systems, retrieval, mixture-of-experts, kernel-fusion, gpu, case-study]
link: "https://blog.bytebytego.com/p/how-metas-andromeda-evaluates-more"
gmail_thread: "1a2bd84548af1a7f"
---

## Summary

A case study of Andromeda, Meta's personalised ads retrieval engine, and how its newest generation scaled from tens of millions to billions of ad evaluations per second. It explains two-stage retrieval and ranking, why recall at retrieval caps the whole system, the two-tower model and its new retrieval mixture-of-experts design, kernel fusion to beat memory-bandwidth limits, moving the whole retrieval pipeline onto one GPU server, and the Meta-NVIDIA tuning work. The thread through it all is that each fix exposed the next bottleneck: compute, then GPU memory traffic, then the network.

## Key takeaways

- Fixing one bottleneck reveals the next: a cheaper model made GPU memory traffic the limit, kernel fusion then made the CPU-GPU network the limit, so Meta co-designed model, software and hardware together ("model-system co-design").
- Retrieval recall caps everything downstream: the ranking model can only score ads that survive retrieval (tens of millions narrowed to a few thousand), so small recall gains matter a lot.
- Retrieval MoE: the single user tower became several expert towers (sequential ad engagement, user cohorts, LLM-derived semantic features), and an ad-aware router picks the top-K experts per ad with attention-based gating. Meta reports near-ranking quality with about 300x fewer inference FLOPs than the 2024 retrieval model.
- Data movement beat compute as the cost: a 128-byte intermediate per ad at 10 billion ads/s is about 1.28 TB/s written and 2.56 TB/s with the read back. Fusing embedding lookup, interaction and scoring into one GPU kernel keeps intermediates in registers and shared memory, reaching over 10 billion ads/s on one GH200.
- Co-locating index matching (targeting eligibility) and top-K selection on the GPU server means only the shortlisted ads leave the box; network traffic fell about 100x and the full pipeline passed 1 billion ads/s per server.
- Hardware tuning: the gating path went from 2.4 to over 10 billion evaluations/s (about 5.3x, 85% of peak HBM bandwidth, close to a plain dot product); INT8 quantisation gave up to 2x over FP16 at comparable accuracy; index matching passed 100 billion candidates/s.
- The 2024 version already used a learned hierarchical index trained jointly with the retrieval model, which allowed about 10,000x more model capacity at manageable cost. Meta credits Andromeda with a 2.4% rise in Facebook conversions since 2025.

## Links

- Meta Andromeda: Powering the Next Generation of Ads Retrieval — Meta's engineering write-up that this article is based on, covering the MoE retrieval model, fused kernels and single-server pipeline. (not read: from issue text; redirect-only link)

## Packages and tools

- [NVIDIA GH200 Grace Hopper Superchip](https://www.nvidia.com/en-us/data-center/grace-hopper-superchip/) — CPU-GPU module Andromeda's retrieval runs on · area: devops-infra

## Worth learning next

- Two-tower retrieval plus vector search (ANN indexes) as the pattern behind recommendation and RAG systems.
- Moving filtering and top-K close to the data in your own services (push predicates into the database or search engine instead of shipping rows to Node.js).

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-metas-andromeda-evaluates-more
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bd84548af1a7f)
