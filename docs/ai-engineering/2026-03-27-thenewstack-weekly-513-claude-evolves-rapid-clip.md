---
title: "Claude continues to evolve at a rapid clip"
source: "The New Stack"
date: 2026-03-27
topic: ai-engineering
tags: [digest, claude, infrastructure-as-code, llm-inference, kubernetes, open-models]
link: ""
gmail_thread: "19d2f6959e5e5afb"
---

## Summary

The New Stack's weekly issue 513 leads with its most-read story: David Eastman testing Claude Dispatch for Cowork, a phone-controlled agent, against the open-source OpenClaw. It also features a New Stack Agents episode with Spacelift and OpenTofu co-founder Marcin Wyszynski on why AI-written infrastructure code needs guardrails, and reader favourites: Brendan Burns predicting AI-generated code will become as invisible as assembly, the donation of llm-d (a Kubernetes blueprint for distributed LLM inference) to the CNCF by IBM, Red Hat and Google, a debate on whether AI will reshape or replace programming languages, and the "blind spot debt" of unvetted models and agents. Smaller items cover writing lower-variance prompts, Chinese open models overtaking US ones in Hugging Face downloads, and Capital One's developer-experience strategy.

## Key takeaways

- AI can generate Terraform/OpenTofu quickly, but most teams won't let it apply changes unchecked: the value is in guardrails (policy checks, plans reviewed before apply) around the generated code, not in the generation.
- llm-d moved to the CNCF as a vendor-neutral way to run distributed LLM inference on Kubernetes across models, accelerators and clouds; worth tracking if inference serving lands on your clusters.
- Brendan Burns's bet: as automated testing matures, developers will stop reading most generated code, the way nobody reads compiler output; reviewers shift to specs and tests.
- Unvetted models, APIs and agents pulled into a codebase are a supply-chain problem; inventory and vet them like any other dependency.
- Inconsistent LLM output is often a prompt problem: tighter structure and explicit constraints reduce variance before you reach for a different model.

## Links

### Week in review

- [Claude Dispatch versus OpenClaw](https://thenewstack.io/claude-dispatch-versus-openclaw/) — David Eastman tries Anthropic's mobile-controlled Cowork agent against its open-source rival; summary from the issue. (not read: fetch limit)
- How to write prompts that reduce variance (Jessica Wachtel) — Argues that when outputs keep missing, the prompt rather than the model is usually at fault, and shows how to get reliable results. (not read: link not resolved)
- [China is winning the open source AI race, but a US company still controls everything underneath](https://thenewstack.io/china-leads-open-ai-models/) — Paul Sawers on Hugging Face data showing Chinese open models leading in downloads and adoption, while the layer beneath stays under US control; summary from the issue. (not read: fetch limit)
- Capital One on being cloud-first, tech-first and developer-first (Jennifer Riggins) — An interview with Capital One's SVP of developer experience. (not read: link not resolved)

### Tech talk

- [AI can write your infrastructure code. There's a reason most teams won't let it.](https://pocketcasts.com/podcast/the-new-stack-podcast/18910720-189c-0132-b004-5f4c86fd3263/ai-can-write-your-infrastructure-code-theres-a-reason-most-teams-wont-let-it/86a278c8-cb28-40f6-a307-744c687c5ad7) — The New Stack Agents episode with Marcin Wyszynski on the new problems AI-generated IaC creates and how guardrails address them; episode page found by search. (not read: fetch limit)

### Reader favourites

- [Kubernetes co-founder Brendan Burns: AI-generated code will become as invisible as assembly](https://thenewstack.io/ai-generated-code-invisible/) — Burns argues that maturing test frameworks will let developers stop reviewing most code and that languages will evolve to suit AI; summary from the issue. (not read: fetch limit)
- [Welcome llm-d to the CNCF](https://www.cncf.io/blog/2026/03/24/welcome-llm-d-to-the-cncf-evolving-kubernetes-into-sota-ai-infrastructure/) — CNCF's announcement of llm-d as a project for scalable, vendor-neutral LLM inference on Kubernetes (the issue links The New Stack's story; this is the primary source found by search). (not read: fetch limit)
- [Will AI force code to evolve or make it extinct?](https://thenewstack.io/ai-programming-languages-future/) — Experts debate whether AI spawns new programming languages or entrenches typed ones such as Rust and TypeScript; summary from the issue. (not read: fetch limit)
- [The AI blind spot debt: the hidden cost killing your innovation strategy](https://thenewstack.io/ai-blind-spot-debt/) — Describes the debt of unvetted models, APIs and agents and a three-pillar strategy to secure the AI supply chain; URL matched by search. (not read: fetch limit)

## Packages and tools

- [llm-d](https://github.com/llm-d/llm-d) — Kubernetes-native distributed LLM inference framework, now a CNCF project. · area: ai-llm
- [OpenTofu](https://opentofu.org/) — Open-source Terraform fork for infrastructure as code. · area: devops-infra
- [Spacelift](https://spacelift.io/) — IaC orchestration and governance platform. · area: devops-infra
- [Claude Cowork Dispatch](https://claude.com/) — Anthropic's agent that runs tasks on your computer, controlled from a phone. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent used as the comparison point. · area: ai-llm

## Worth learning next

- Add a policy-as-code gate (OPA or similar) to an IaC pipeline before allowing agent-written changes.
- How llm-d splits prefill and decode and routes requests by KV-cache locality on Kubernetes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d2f6959e5e5afb)
