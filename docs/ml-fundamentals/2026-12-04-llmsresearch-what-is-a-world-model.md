---
title: "What Is a World Model, and Why Is Everyone Suddenly Building One?"
source: "LLMs Research"
date: 2026-12-04
topic: ml-fundamentals
tags: [world-models, ai-research, reinforcement-learning, agents]
link: "https://llmsresearch.substack.com/p/what-is-a-world-model-and-why-is"
gmail_thread: "1a24140da44ca8e0"
---

## Summary

A plain-language explainer of "world models", a term that appeared in about 122 of roughly 2,200 notable AI papers in two months but means several different things. It traces the idea from Craik's 1943 "small-scale model" and Ha and Schmidhuber's 2018 paper, defines the core question a world model answers, and sorts current work into five species by what they predict and what counts as an action.

## Key takeaways

- Core definition: given the current state and an action, predict what happens next, so an agent can try things cheaply in imagination instead of in the real world.
- Playable video models (e.g. Genie 3) predict pixels from keyboard actions in real time; their weakness is memory and consistency when you look away and back.
- Robot world-action models predict the scene after a robot action, letting robots practise in learned simulation rather than on costly hardware.
- Abstract predictors (LeCun's JEPA line, V-JEPA 2) predict compact representations rather than pixels and can be used for planning, at the cost of not being visually inspectable.
- Software simulators: LLMs pretend to be a website, tool or user so agents can practise without real-world consequences; often text-only.
- The "inside your chatbot" question: whether LLMs build internal world models from text alone (e.g. the Othello board-representation study) is still debated.
- Why now: text data is largely exhausted, video models got good enough, and cheap simulators are valuable for training agents; there is also plenty of rebranding.

## Links

- [What Is a World Model, and Why Is Everyone Suddenly Building One?](https://llmsresearch.substack.com/p/what-is-a-world-model-and-why-is) — The article itself, which links to no outside sources apart from a sponsor slot: it defines a world model as a predictor of what happens after an action, traces the idea from Craik (1943) to Ha and Schmidhuber (2018), and sorts current work into five kinds.

## Worth learning next

- LLM-simulated environments for testing your own agents (mock tools/APIs) before giving them real access.
- Reinforcement learning basics (environment, policy, reward) as background for agent training papers.

## Source

- Issue on the web: https://llmsresearch.substack.com/p/what-is-a-world-model-and-why-is
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a24140da44ca8e0)
