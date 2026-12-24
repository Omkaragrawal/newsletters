---
title: "Clouded Judgement 2.20.26 - The SSD / Memory Reckoning"
source: "Clouded Judgement (Jamin Ball)"
date: 2026-02-20
topic: business-strategy
tags: [ai-infrastructure, memory, storage, valuations, saas]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-22026-the-ssd-memory"
gmail_thread: "19c7adc8f2d175b1"
---

## Summary

Jamin Ball and Hammerspace founder David Flynn (who built Fusion-io) explain why memory and storage stocks have run up so hard: the AI bottleneck is moving from compute to memory and NAND flash. Inference is session based and data bound, AI pipelines now generate more data (embeddings, indexes, synthetic data, logs) than they consume, and the KV cache grows with context length, concurrency and agent run time. After a downturn in which makers cut output, demand outran supply, and long-term contracts already cover capacity for 2027. The piece argues that legacy enterprise storage wastes flash through tiering that assumes cold data and NAS data paths with 8 to 10 copies, and pitches orchestration (using GPU servers' local NVMe as a shared tier, HDD for cold data, one global namespace) as the answer. The usual SaaS multiples update follows.

## Key takeaways

- Inference turns AI from compute bound to data bound: KV cache memory scales with prompt length, context window, concurrent users and agent run time, unlike fixed model weights, so more usage means more memory across the whole hierarchy.
- Memory stocks rose sharply over the past year: SK Hynix and Micron up more than 300%, Western Digital more than 400%, Kioxia about 1,000% and Sandisk more than 1,200%.
- The NAND shortage looks structural, not cyclical: makers slashed output in the last downturn and multi-year supply deals now cover capacity that won't exist until 2027.
- A traditional NAS path from NVMe to a GPU goes through storage node, controller and client CPUs and NICs, about 8 to 10 copies or hops; using a GPU server's local NVMe as shared Tier-0 storage cuts that to one.
- Higher flash prices raise the all-in cost per deployed GPU; hyperscalers can pass it on, but for enterprises the "flash tax" can kill AI cluster projects, and storage delays leave GPUs idle.
- SaaS snapshot: overall median EV/NTM revenue 3.2x, top-5 median 18.4x, high-growth median 10.7x; median NTM growth 12%, net retention 108%, CAC payback 36 months.

## Links

- [David Flynn (LinkedIn)](https://www.linkedin.com/in/david-flynn-57736b1/) — Profile of the Hammerspace founder and CEO who co-wrote the piece; previously founded Fusion-io. (not read: failed)
- [Hammerspace](https://hammerspace.com/) — Data platform for AI and HPC that puts existing NAS, object and cloud storage plus new storage behind one global namespace; claims data is usable for AI in minutes and costs fall by mixing flash with cheaper HDD without migrating data.

## Packages and tools

- [Hammerspace](https://hammerspace.com/) — Global-namespace data orchestration and storage platform for AI/HPC, with Tier-0 use of GPU servers' local NVMe. · area: devops-infra

## Worth exploring next

- How the KV cache works in LLM inference and why its memory cost grows with context and concurrency (ties to inference serving).
- The memory and NAND supply cycle and how it affects cloud GPU pricing.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-22026-the-ssd-memory
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c7adc8f2d175b1)
