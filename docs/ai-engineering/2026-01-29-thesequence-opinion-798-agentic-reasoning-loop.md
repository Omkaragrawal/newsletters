---
title: "The Sequence Opinion #798: Inside the Most Important Paper in Agentic Reasoning: Why the Loop is the Logic"
source: "TheSequence"
date: 2026-01-29
topic: ai-engineering
tags: [reasoning, agent-loop, multi-agent, self-improving-agents, research-papers]
link: "https://thesequence.substack.com/p/the-sequence-opinion-798-inside-the"
gmail_thread: "19c09aa1b7bf6564"
---

## Summary

An opinion piece built on a large multi-lab survey of agentic reasoning for LLMs (authors from DeepMind, Amazon, Meta, Yale and others). The free opening argues that a single prompt-in, completion-out pass is "System 1" pattern matching, and that real-world tasks reward agency instead. Its thesis is that reasoning is a property of the feedback loop around a model rather than of the model itself, so the field is moving from a "Model Age" focused on parameter counts to an "Agentic Age" focused on loop architecture, with the environment acting as a new hidden layer. Everything after that thesis heading is paywalled; the survey it discusses is summarised below from its arXiv page.

## Key takeaways

- Treat reasoning quality as a system property: planning, tool calls, observation and retry around the model often matter more than a bigger model.
- The survey sorts agentic reasoning into three layers: foundational single-agent skills (planning, tool use, search), self-evolving agents that improve through feedback and memory, and collective multi-agent coordination.
- It splits methods into in-context reasoning (more test-time interaction through orchestration) and post-training reasoning (RL and fine-tuning that bake behaviour into weights), which maps to "build a harness" versus "train the model".
- Open problems it names are a useful checklist for agent builders: personalization, long-horizon interaction, world models, scalable multi-agent training and governance in deployment.

## Links

- [A Survey of Agentic Reasoning for Large Language Models: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538) — A 27-author survey that frames LLMs as agents that plan, act and learn by interacting with an environment, organises the field by environment dynamics (foundational, self-evolving, collective), reasoning mode (in-context vs post-training) and application domains, and lists open challenges; it is a roadmap with no new experiments.
- [The Sequence Opinion #798](https://thesequence.substack.com/p/the-sequence-opinion-798-inside-the) — The full essay; only the introduction and thesis are free. (not read: paywall)

## Worth learning next

- Agent loop design: plan, act, observe and reflect cycles, and where to put memory and feedback in a Node.js agent service.
- The difference between test-time scaffolding and RL post-training, and how it affects build-versus-buy choices for agent features.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-opinion-798-inside-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c09aa1b7bf6564)
