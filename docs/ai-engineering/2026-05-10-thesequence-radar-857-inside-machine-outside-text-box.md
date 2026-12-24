---
title: "The Sequence Radar #857: Last Week in AI: Inside the Machine, Outside the Text Box"
source: "TheSequence"
date: 2026-05-10
topic: ai-engineering
tags: [ai-news, interpretability, long-context, speculative-decoding, voice-ai, ai-funding]
link: "https://thesequence.substack.com/p/the-sequence-radar-857-last-week"
gmail_thread: "19e11928d4f5c1bf"
---

## Summary

TheSequence's weekly radar frames the week as AI shifting from a model race to an infrastructure race. The editorial covers Anthropic's Natural Language Autoencoders (turning hidden activations into readable text), OpenAI's new realtime voice models, Subquadratic's disputed 12M-token context claim, and huge valuations for DeepSeek, Moonshot and Sierra. The research section lists six papers on interpretability, self-evolving agent skills, diffusion distillation, token economics for agents, counting as a reliability probe and metacognition against hallucinations, followed by releases and ten funding and deal items.

## Key takeaways

- Natural Language Autoencoders compress a model's internal activations into text and then rebuild the activations from that text; Anthropic used them in audits to spot when a model privately knows it is being tested. The explanations can still be incomplete or misleading.
- A 12M-token window, if real, would put pressure on today's RAG, chunking and memory scaffolding, but a bigger window is not the same as reliable reasoning across it.
- Treat an agent stack as a marginal-token allocator: weigh quality, cost, latency and risk for each extra token, which explains failures such as over-routing, over-delegation and cache misuse when layers are tuned separately.
- Counting repeated symbols until a model fails isolates procedural reliability from knowledge; models appear to rely on limited count-like internal state and then fall back to guessing.
- Gemma's multi-token-prediction drafters bring speculative decoding (several tokens per step) to an open model family for faster inference.
- Applied agents are big businesses: Sierra raised $950M at over $15B post-money with $150M ARR, and SAP blocked third-party agents such as OpenClaw from its APIs while buying Prior Labs.

## Links

### AI research

- [Natural Language Autoencoders (Anthropic)](https://www.anthropic.com/research/natural-language-autoencoders) — Technique that translates Claude's activations into text to surface unspoken reasoning during safety testing. (not read: fetch limit)
- [SkillOS: Learning Skill Curation for Self-Evolving Agents](https://arxiv.org/pdf/2605.06614) — A trainable curator learns via RL to update an external skill library used by a frozen agent, improving long-horizon tasks from sparse feedback. (not read: fetch limit)
- [D-OPSD: On-Policy Self-Distillation for Step-Distilled Diffusion Models](https://arxiv.org/abs/2605.05204) — Fine-tunes few-step diffusion models on new concepts by letting the model act as its own teacher with different multimodal contexts. (not read: fetch limit)
- [Agentic AI Systems Should Be Designed as Marginal Token Allocators](https://zhusq20.github.io/Agent_Token_Economics/) — Position paper that treats agent systems as economies allocating tokens by quality, cost, latency and risk. (not read: fetch limit)
- [Counting as a minimal probe of language model reliability](https://arxiv.org/abs/2605.02028) — Stanford's Stable Counting Capacity test shows procedural rule-following collapses once finite internal counting state runs out. (not read: fetch limit)
- [Hallucinations Undermine Trust; Metacognition is a Way Forward](https://arxiv.org/abs/2605.01428) — Google Research argues for "faithful uncertainty", aligning what a model says about its confidence with its actual uncertainty. (not read: fetch limit)

### AI tech releases

- [Advancing voice intelligence with new models in the API (OpenAI)](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) — Three new audio models for building realtime voice apps. (not read: fetch limit)
- [Accelerating Gemma 4 with multi-token prediction drafters](https://blog.google/innovation-and-ai/technology/developers-tools/multi-token-prediction-gemma-4/) — Google's MTP drafters for speculative decoding with Gemma. (not read: fetch limit)

### AI news

- DeepSeek targeting a $45B valuation in its first funding round — Talks led by China's state "Big Fund", mainly to issue employee equity and curb poaching. (not read: link not resolved)
- SpaceX "Terafab" chip factory — Plan for a $55B to $119B vertically integrated fab in Texas with Tesla and Intel. (not read: link not resolved)
- Ethos $22.75M Series A — a16z-led round for a voice-agent expert network onboarding about 35,000 experts a week. (not read: link not resolved)
- QuTwo at a $380M valuation — Angel round for an orchestration OS spanning classical, hybrid and quantum-inspired workloads. (not read: link not resolved)
- SAP acquires Prior Labs and blocks rival agents — Tabular foundation-model lab bought with a €1B commitment; API policy now admits only SAP-endorsed agents. (not read: link not resolved)
- CopilotKit $27M Series A — Funding for the open AG-UI protocol and a self-hosted enterprise layer for in-app agents. (not read: link not resolved)
- Sierra $950M raise — Customer-experience agent platform valued above $15B, serving over 40% of the Fortune 50. (not read: link not resolved)
- Moonshot AI / Kimi at a $20B valuation — About $2B raised after Kimi passed $200M ARR. (not read: link not resolved)
- Snap and Perplexity end their $400M deal — Partnership to put Perplexity search in Snapchat ended in Q1. (not read: link not resolved)
- [Subquadratic launches SubQ with 12M-token context](https://siliconangle.com/2026/05/05/subquadratic-launches-29m-bring-12m-token-context-windows-ai/) — $29M seed for a model on fully subquadratic attention, claiming about 1,000x less attention compute. (not read: fetch limit)

## Packages and tools

- [Gemma](https://ai.google.dev/gemma) — Google's open model family, now with multi-token-prediction drafters for speculative decoding. · area: ai-llm
- [CopilotKit](https://github.com/CopilotKit/CopilotKit) — Open-source framework and AG-UI protocol for embedding agent UIs in apps. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal agent, named as one of the third-party agents SAP now blocks. · area: ai-llm

## Worth learning next

- Speculative decoding and multi-token prediction: how draft models cut inference latency in serving stacks.
- Cost-aware agent routing: budget tokens per step by quality, latency and risk.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-radar-857-last-week
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e11928d4f5c1bf)
