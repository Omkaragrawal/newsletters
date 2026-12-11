---
title: "How BMW Migrated 24.5M Cars"
source: "Hungry Minds"
date: 2026-11-02
topic: cloud-aws
tags: [aws, migration, ci-cd, kubernetes, digest]
link: "https://hungrymindsdev.substack.com/p/how-bmw-migrated-245m-cars"
---

## Summary

The weekly digest's lead case study covers BMW Connected Company moving its Orbit platform (services for 24.5M connected vehicles, 130K+ daily builds and deployments) from x86 to Arm-based AWS Graviton without disrupting service. The rest of the issue summarises reads on agent evaluation via simulated users, local dev services with NixOS VMs, fixing the gap behind production bugs, and AI news (cheaper OpenAI models, a sandbox-escape incident via DNS, DeepMind's Genie 4).

## Key takeaways

- BMW replaced fixed EKS managed node groups with Karpenter-managed, policy-driven node pools, including dedicated Graviton capacity that teams opt into via scheduling.
- Self-hosted GitHub Actions runners were extended to build for both x86 and Arm, with parallel pipelines so each application could move on its own schedule.
- Rollout was staged from CI runners to the shared container platform; coexisting architectures beat a big-bang cutover. Reported results: lower cost per build minute and faster builds (no percentage given).
- The hard part of a processor migration is making the new path safe to try: build, test and hosting support for both architectures first.
- DigitalOcean's agent simulations judge a whole multi-turn conversation and tool-call trajectory against a simulated user, not single answers.
- After a production bug, look for the missing guardrail, observability or recovery path, not just the failing line. Coding tip: after an agent or async job reports success, assert the persisted state and side effects, not the success message.

## Worth learning next

- Multi-arch Docker images (buildx, manifest lists) and Karpenter node pools for mixing Graviton and x86 on EKS.
- Trajectory-level evaluation for tool-using agents.
