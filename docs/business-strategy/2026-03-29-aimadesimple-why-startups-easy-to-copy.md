---
title: "Why Some Startups Are Easy to Copy While Others Aren’t"
source: "Artificial Intelligence Made Simple"
date: 2026-03-29
topic: business-strategy
tags: [startups, ai-industry, conways-law, ai-coding, legal-ai, moats]
link: "https://www.artificialintelligencemadesimple.com/p/why-some-startups-are-easy-to-copy"
gmail_thread: "19d396cce39e6188"
---

## Summary

Devansh argues that "incumbents will just copy it" only holds when a startup improves the existing workflow; when a product changes the workflow itself, the incumbent has to change its metrics, org chart and culture, which it rarely does. He explains this with an "evolutionary valley" (a better design first requires getting worse), outdated "units of value" and Conway's Law, then applies it to three cases: Apple missing open-ended AI assistants despite its hardware and trust, the coding-tool shifts from Copilot (autocomplete) to Cursor (delegation) to Claude Code (autonomous execution), and legal AI, where he says first-wave tools built on flat vector retrieval plus single-path generation will be displaced. The legal section promotes his own company's product and open-source research.

## Key takeaways

- Test any startup (or your own idea) by asking whether it optimizes the current workflow (a wrapper the incumbent can copy or buy) or changes what goes in, what comes out and how the user works (hard to absorb).
- Incumbents avoid the "valley": quarterly reviews, annual budgets, frequent reorgs and approval layers reward stability, so they stretch the old system instead of rebuilding.
- A new evaluation metric is a sign of a paradigm shift: coding agents started being judged by how long they run unattended, not by single-suggestion quality, because they can run commands, run tests and iterate.
- Agent loops work in coding because tests and compilers give an external ground truth; domains like law lack that, so tool-use loops degrade and early commitment in autoregressive decoding becomes the bottleneck.
- Embedding similarity captures surface wording, not structure such as binding vs persuasive authority or conditional applicability, so flat RAG can surface what looks similar rather than what governs; the author proposes exploring several latent reasoning paths and hierarchical embeddings instead.
- Founders with deep experience in the current generation should be pressed on what they fundamentally dislike about it; category-defining shifts often come from outsiders.

## Links

- [How an engineer went from junior to principal](https://www.artificialintelligencemadesimple.com/p/an-engineer-went-from-junior-to-principal) — The author's earlier guide on communication and getting buy-in for projects as an engineer. (not read: fetch limit)
- [AI market report, February 2026](https://www.artificialintelligencemadesimple.com/p/ai-market-report-feb-2026-ten-frontier) — Earlier market analysis used for how Claude Code changed the success criteria for coding assistants. (not read: fetch limit)
- [How to use Claude Code for maximum results](https://www.artificialintelligencemadesimple.com/p/how-to-use-claude-code-for-maximum) — The author's Claude Code guide. (not read: fetch limit)
- [The Cursor mirage](https://www.artificialintelligencemadesimple.com/p/the-cursor-mirage) — Earlier piece on Cursor's structural problems. (not read: fetch limit)
- [How to teach LLMs to reason](https://www.artificialintelligencemadesimple.com/p/how-to-teach-llms-to-reason-for-50) — Explainer on latent space reasoning: perturbing latent states to explore different reasoning paths without retraining. (not read: fetch limit)
- [Harvey AI thread on r/legaltech](https://www.reddit.com/r/legaltech/comments/1qrio2s/harvey_ai/) — Practitioner discussion the author cites, critical of Harvey as a wrapper. (not read: fetch limit)
- [Legal AI onboarding post](https://www.reddit.com/user/h0l0gramco/comments/1nq7buw/sept_2025_we_finished_onboarding_legal_ai/) — Reddit post cited as user feedback on legal AI tools. (not read: fetch limit)

## Packages and tools

- [Latent-Space-Reasoning](https://github.com/dl1683/Latent-Space-Reasoning) — Open-source code for exploring alternative reasoning trajectories via latent perturbations; the author reports a Qwen3-4B arithmetic score rising from 32.0% to 51.6% without training. · area: ai-llm
- [moonshot-fractal-embeddings](https://github.com/dl1683/moonshot-fractal-embeddings) — Hierarchical ("fractal") embedding approach instead of one flat semantic space. · area: ai-llm
- [frac-bio-embed](https://github.com/rcurrie/frac-bio-embed) — Independent application of fractal embeddings to single-cell biology (7.9M cells, 203 types). · area: ai-llm

## Worth exploring next

- Conway's Law in practice: how team boundaries shape the services and APIs you ship.
- Where flat vector RAG fails in domains with hierarchy or conditional rules, and how structured retrieval (metadata, graphs) helps.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/why-some-startups-are-easy-to-copy
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d396cce39e6188)
