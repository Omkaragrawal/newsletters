---
title: "The SDLC is now a loop"
source: "Towards Data Science"
date: 2026-12-22
topic: ai-engineering
tags: [ai-agents, hallucination, forecasting, digest]
link: ""
gmail_thread: "1a29ad5e0855a784"
---

## Summary

The TDS Daily for December 21, 2026. The lead piece argues the software development lifecycle becomes a loop when agents both build software and are the software. Other new articles cover OLS vs bottom-up forecast reconciliation, a simulation showing 10x more data only modestly lowers a hallucination floor, inverse-problem identifiability and a ChatGPT-built oil map; last week's favourites include LLM-built data pipelines and the economics of agentic retrieval.

## Key takeaways

- Treat agent systems as a continuous loop (build, observe, evaluate, change) rather than a linear SDLC, because agents keep changing behaviour after release.
- More training data is not a cure for hallucinations: in a simulation, 10x more data cut the hallucination floor by only 34% to 54%.
- In hierarchical forecast reconciliation, the choice of weights decides whether OLS or bottom-up wins, not the method name.
- Agentic retrieval turns one user question into many searches, so retrieval cost scales with agent behaviour, not with user traffic.
- With LLMs writing pipeline code, design becomes the bottleneck (from last week's favourites).

## Links

### Today's latest

- [Turn the SDLC Into a Loop for Agents That Build and Become Software](https://towardsdatascience.com/turn-the-sdlc-into-a-loop-for-agents-that-build-and-become-software/) — Argues the lifecycle for agent-based software must become a continuous loop of building, observing and improving. (not read: from issue text)
- [OLS vs. Bottom-Up Forecast Reconciliation: Weights Decide Who Wins](https://towardsdatascience.com/ols-vs-bottom-up-forecast-reconciliation-weights-decide-who-wins/) — Compares two hierarchical forecast reconciliation approaches and shows the weighting drives the outcome. (not read: from issue text)
- [10x More Data Cut a Simulated AI Hallucination Floor by Just 34% to 54%](https://towardsdatascience.com/10x-more-data-cut-a-simulated-ai-hallucination-floor-by-just-34-to-54/) — A simulation of how far more data reduces a model's baseline hallucination rate. (not read: from issue text)
- [Inverse Problem Identifiability, Explained Through Constraint Sets](https://towardsdatascience.com/inverse-problem-identifiability-explained-through-constraint-sets/) — Explains when an inverse problem's parameters can be uniquely recovered, using constraint sets. (not read: from issue text)
- [A World Oil Map That ChatGPT Built and Updates Weekly](https://towardsdatascience.com/a-world-oil-map-that-chatgpt-built-and-updates-weekly/) — A project showcase of an LLM-built, weekly-refreshed data visualisation. (not read: from issue text)

### Reader favourites

- [Data Science Has Split in Two: 3 Questions to Pick Your Side](https://towardsdatascience.com/data-science-has-split-in-two-3-questions-to-pick-your-side/) — Career piece on the split between data science tracks. Filed earlier as its own note. (not read: from issue text)
- [I Built 20+ Pipelines in 3 Months With LLMs. Design Became the Hard Part](https://towardsdatascience.com/i-built-20-pipelines-in-3-months-with-llms-design-became-the-hard-part/) — Lessons from building many data pipelines with LLM help. Filed earlier as its own note. (not read: from issue text)
- [One Question, Many Searches. It's the Economics of Agentic Retrieval.](https://thenewstack.io/ai-agent-search-economics/) — The New Stack on how agents multiply search calls per question and what that does to cost. (not read: from issue text)

## Worth learning next

- Agent evaluation loops in production: traces, offline evals and regression gates before each prompt or model change.
- Cost modelling for agentic retrieval: searches per question, caching and budget caps in a Node.js backend.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29ad5e0855a784)
