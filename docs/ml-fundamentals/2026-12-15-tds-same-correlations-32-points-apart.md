---
title: "TDS Daily: Same correlations, 32.6 points apart (plus a 5-level layer for company expertise)"
source: "Towards Data Science"
date: 2026-12-15
topic: ml-fundamentals
tags: [data-analysis, neural-networks, knowledge-graphs, evaluation, forecasting]
link: ""
gmail_thread: "1a276ca8da59df9d"
---

## Summary

A Towards Data Science daily digest. The lead piece shows five datasets with an identical correlation matrix where the same MLP scores anywhere from about 66% to 99%. A second piece lays out a five-level "expertise layer" for turning company knowledge into an AI advantage; the rest covers AI-detector false flags, a forecasting rule flipped by a one-day calendar shift, and last week's favourites (uv vs pip vs Poetry, a rollback-as-config migration pattern).

## Key takeaways

- A correlation matrix is a summary, not a description of the data: five 2D datasets with the same Pearson correlations gave one MLP accuracies from about 66% (Gaussian) to about 99% (XOR-like), so always look at scatter plots, tails and nonlinear dependence before trusting it.
- Repeat experiments across seeds and keep simple baselines (logistic regression, tree, SVM) next to the neural net, so a gap is attributed to the data rather than to luck.
- Company expertise for AI can be layered: informed (documents and evidence), structured (taxonomies, ontologies, knowledge graphs), procedural (workflows, playbooks), contextual (strategy and constraints) and judgment (recorded human decisions used as precedents).
- Start the expertise layer with one expertise-heavy process that has a clear target value, build it with domain experts and measure value at each phase.
- Rare false flags concentrate: a simulated 1% AI detector put almost all repeat false flags on a small slice of writers, so a low overall error rate can still be unfair to individuals.
- Small calendar shifts can change which forecasting rule looks best, so backtest on several alignments before choosing.

## Links

- [Identical Correlation Matrices Hid a 32.6-Point MLP Accuracy Gap](https://towardsdatascience.com/identical-correlation-matrices-hid-a-326-point-mlp-accuracy-gap/) — Builds Gaussian, XOR-like, ring, cluster and heavy-tailed datasets that share one correlation matrix and trains the same two-layer MLP plus classic baselines on each; accuracy ranges from about 66% to 99%, so correlation alone is only a quick check.
- [Turn Company Knowledge Into an AI Advantage With a 5-Level Expertise Layer](https://towardsdatascience.com/turn-company-knowledge-into-an-ai-advantage-with-a-5-level-expertise-layer/) — Describes five levels of company knowledge, from documents up to recorded judgment, and recommends starting with one high-value process, building with domain experts and measuring value per phase.
- [I Simulated a 1% AI Detector. 97.8% of Repeat False Flags Hit 12% of Writers](https://towardsdatascience.com/i-simulated-a-1-ai-detector-978-of-repeat-false-flags-hit-12-of-writers/) — A simulation showing that even a detector with a 1% false-positive rate repeatedly flags the same minority of writers. (not read: from issue text)
- [A One-Day Calendar Shift Flipped the Best Forecast Rule for 3 of 5 Products](https://towardsdatascience.com/a-one-day-calendar-shift-flipped-the-best-forecast-rule-for-3-of-5-products/) — Shows that moving the calendar by one day changed which forecasting rule won for most products in the test. (not read: from issue text)
- [A World Oil Map That ChatGPT Built and Updates Weekly](https://towardsdatascience.com/a-world-oil-map-that-chatgpt-built-and-updates-weekly/) — A project where ChatGPT builds and refreshes a world oil data map each week. (not read: from issue text)
- [pip vs. Poetry vs. uv, Tested: uv Wins Cached Installs at 6.89 Seconds](https://towardsdatascience.com/pip-vs-poetry-vs-uv-tested-uv-wins-cached-installs-at-689-seconds/) — Benchmarks the three Python package managers; uv is fastest on cached installs. (not read: from issue text)
- [The Migration Pattern That Turns Rollback Into a Config Change, Not a Fire Drill](https://thenewstack.io/compute-pointer-migration-rollback/) — The New Stack on a "compute pointer" migration pattern where rolling back means flipping configuration instead of redeploying. (not read: from issue text)
- [Build AI Agents in One YAML File](https://codecut.insightmediagroup.io/quick-tips-docling-rs-rust-powered-docling-4-3x-faster-on-pdfs-2) — CodeCut quick tip on defining an AI agent in a single YAML file. (not read: from issue text)

## Packages and tools

- [scikit-learn](https://scikit-learn.org/) — Python ML library used for the MLP and baseline models in the correlation experiment. · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Fast Python package and project manager, the winner of the cached-install benchmark. · area: build-tooling
- [Poetry](https://python-poetry.org/) — Python dependency and packaging tool in the benchmark. · area: build-tooling
- [pip](https://pip.pypa.io/) — Standard Python package installer, the benchmark baseline. · area: build-tooling

## Worth learning next

- Nonlinear dependence measures (mutual information, distance correlation) as a check beyond Pearson when profiling data for a model.
- Knowledge-graph or ontology layers behind a RAG system, matching the "structured" and "procedural" levels of the expertise layer.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a276ca8da59df9d)
