---
title: "25 firms defend open weights – Anthropic, OpenAI abstain"
source: "The New Stack"
date: 2026-07-25
topic: ai-engineering
tags: [open-weight-models, distillation, ai-policy, model-routing, ai-agents, weekly-digest]
link: ""
gmail_thread: "19f996390aace81e"
---

## Summary

Weekly update issue 530 leads with the policy fight over open-weight AI: the White House accused Moonshot AI of stealing US model IP through distillation, about 200 startups wrote to the president asking him not to cut off open models, and 25 organisations including Microsoft, Nvidia and Meta warned against premature restrictions and defended distillation; Anthropic and OpenAI did not sign. The editor argues that running open Chinese models is a mainstream way for startups to keep token bills down. Other reads cover dueling voice updates from OpenAI and Anthropic, model routers at Cursor, Ramp and Meta, running agent workloads on Arm-based Google Axion CPUs, the "invisible data" that agents miss, and an Nvidia interview on combining local and frontier models.

## Key takeaways

- The practical stake for developers is access to cheap, downloadable models they can adapt and self-host; restrictions on open weights or distillation would hit the cost structure of many AI-native products.
- Model routing is becoming its own product category: companies send each request to the cheapest model that can handle it, often with local or open models in front and a frontier model as the fallback.
- Many agent tasks (tool calls, orchestration, sandboxed code) are CPU-bound, so Arm CPUs such as Google Axion with GKE Agent Sandbox can cut cost compared with GPUs.
- Agents fail on undocumented institutional reasoning, the "why" behind past decisions, so capture decision context where agents can retrieve it.
- Quote of the week: an agent's attack surface is both larger and more dynamic than a traditional service's.

## Links

### Lead story

- [Microsoft, Nvidia, Meta and 22 others defended open weights. Anthropic and OpenAI didn't sign.](https://thenewstack.io/microsoft-nvidia-meta-and-open-weights/) — The full story on the joint statement against premature restrictions on open weights and in defence of distillation. (not read: fetch limit)
- [Kimi K3: White House alleges Fable 5 siphoning](https://thenewstack.io/moonshot-fable5-distillation-accusations/) — The White House's accusation that Moonshot distilled a US frontier model, and the sanctions floated in response. (not read: fetch limit)

### TNS essential reads

- [OpenAI and Anthropic both speak at once with dueling voice updates](https://thenewstack.io/voice-ai-openai-anthropic/) — Two voice launches with different aims: hands-free desktop control on one side, deeper technical conversation on the other. (not read: fetch limit)
- [Cursor, Ramp, and Meta are all building model routers](https://thenewstack.io/cursor-ramp-meta-model-router/) — Routing requests to the right model as companies move past single-model strategies, and why two of the three also want their own models. (not read: fetch limit)
- [Arm and Google offer a smarter option to run agentic AI workloads](https://thenewstack.io/cpu-agentic-ai-axion/) — How Axion CPUs and GKE Agent Sandbox lower the cost of running agents. (not read: fetch limit)
- [The organizational iceberg: the invisible data breaking your AI agents](https://thenewstack.io/invisible-data-ai-agents/) — Capturing the reasoning behind organisational decisions so agents don't act without it. (not read: fetch limit)
- [How Nvidia thinks about local and frontier models](https://thenewstack.io/nvidia-local-frontier-models/) — Interview with Nvidia's Joey Conway on local and open models working beside frontier models with a router between them, and adapting open models to a company's needs. (not read: fetch limit)

## Packages and tools

- [GKE Agent Sandbox](https://cloud.google.com/kubernetes-engine) — Google Kubernetes Engine feature for running agent code in isolated sandboxes. · area: devops-infra

## Worth learning next

- Building a simple model router in a Node.js backend: cost-based routing with a frontier fallback.
- How distillation works and why it is contested legally and technically.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f996390aace81e)
