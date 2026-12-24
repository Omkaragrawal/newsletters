---
title: "[Hands-on] Build a Real-Time Satellite Tracker with Claude Code"
source: "Daily Dose of Data Science"
date: 2026-06-16
topic: llm-usage
tags: [claude-code, mcp, time-series, postgres, open-weight-models, agi]
link: "https://blog.dailydoseofds.com/p/hands-on-build-a-real-time-satellite"
gmail_thread: "19ecd9583d66303a"
---

## Summary

A sponsored walkthrough (Tiger Data) shows Claude Code building a full-stack satellite tracker from one prompt: it provisions a managed TimescaleDB service through the Tiger CLI's MCP server, creates a hypertable for position snapshots of 10,000+ satellites every 5 minutes, adds continuous aggregates per constellation per hour, pulls TLE data from CelesTrak, computes positions with satellite.js and renders a Next.js + Three.js globe with a 2000-2026 launch-date slider. The issue opens with a short take on the Mythos shutdown (owning open weights versus renting a frontier API) and closes with a summary of Google DeepMind's "From AGI to ASI" paper.

## Key takeaways

- One detailed prompt that names the schema (columns, hypertable, snapshot interval, aggregates), the data source and the UI behaviour lets a coding agent provision infra and build the app in a single session, when the agent has an MCP server for the database platform.
- Time-series pattern: hypertables partition by timestamp so each query touches only the relevant chunk, and continuous aggregates serve "average Starlink altitude over 24h" from pre-computed rollups; on plain Postgres you would hand-roll partitioning and index tuning as snapshots pile up.
- The Mythos lesson as framed here: cheaper tokens were never the main argument for open models; weights on your own hardware cannot be revoked, and the lasting value sits in your post-training data, evals and behaviour shaping.
- DeepMind's "From AGI to ASI" argues that copying a human-level AI a million times (shared memory, faster than people) could outthink whole labs before any single model is a genius; it lists four paths (scaling, new methods, AI improving AI, organised swarms of AIs) and blockers (data, cost and energy, harder research), and predicts successive waves rather than one overnight jump.
- The open question the paper flags: today's models remix existing human ideas but have not invented a genuinely new one (Hassabis's test: give an AI only what was known in 1900 and see if it finds relativity).

## Links

- [Lin Qiao on X about Mythos and renting intelligence](https://x.com/lqiao/status/2066403957824688462) — The post the authors recommend on why depending on a closed frontier API is a platform risk and what open weights change. (not read: failed)
- [From AGI to ASI (Google DeepMind, arXiv)](https://arxiv.org/pdf/2606.12683) — Paper mapping how human-level AI could scale to superintelligence through copying, recursion and coordination, and what could slow it. (not read: fetch limit)
- [Speedcast on Tiger Cloud](https://fandf.co/4xq7IYl) — Sponsor case study of monitoring 12,000+ Starlink terminals and ingesting about 20 GB/hour of telemetry. (not read: fetch limit)

### From the author's course list

- [Model Context Protocol crash course](https://www.dailydoseofds.com/model-context-protocol-crash-course-part-1/) — Nine-part series on building with MCP. (not read: fetch limit)
- [AI agents crash course](https://www.dailydoseofds.com/ai-agents-crash-course-part-1-with-implementation/) — Fourteen-part series on building agentic systems with implementations. (not read: fetch limit)
- [Building RAG systems crash course](https://www.dailydoseofds.com/a-crash-course-on-building-rag-systems-part-1-with-implementations/) — Series on building, evaluating and scaling RAG apps. (not read: fetch limit)
- [Bi-encoders and cross-encoders for sentence-pair scoring](https://www.dailydoseofds.com/bi-encoders-and-cross-encoders-for-sentence-pair-similarity-scoring-part-1/) — Scalable approaches to pairwise context scoring. (not read: fetch limit)
- [Quantization: run models on tiny hardware](https://www.dailydoseofds.com/quantization-optimize-ml-models-to-run-them-on-tiny-hardware/) — Techniques for running large models on small devices. (not read: fetch limit)
- [Conformal predictions](https://www.dailydoseofds.com/conformal-predictions-build-confidence-in-your-ml-models-predictions/) — Prediction intervals and sets with statistical guarantees. (not read: fetch limit)
- [Causality crash course](https://www.dailydoseofds.com/a-crash-course-on-causality-part-1/) — Causal inference for business questions. (not read: fetch limit)
- [How to scale model training](https://www.dailydoseofds.com/how-to-scale-model-training/) — Practical guide to scaling ML training. (not read: fetch limit)
- [Testing ML models in production](https://www.dailydoseofds.com/5-must-know-ways-to-test-ml-models-in-production-implementation-included/) — Five ways to test new models safely in production. (not read: fetch limit)
- [Federated learning](https://www.dailydoseofds.com/federated-learning-a-critical-step-towards-privacy-preserving-machine-learning/) — Privacy-first ML by training across devices. (not read: fetch limit)
- [Model compression](https://www.dailydoseofds.com/model-compression-a-critical-step-towards-efficient-machine-learning/) — Six techniques to shrink ML models. (not read: fetch limit)

## Packages and tools

- [Tiger CLI](https://github.com/timescale/tiger-cli) — Open-source (Apache 2.0) CLI and MCP server for Tiger Cloud; `tiger mcp install claude-code` lets an agent create services, run SQL and query docs (sponsor). · area: databases-orms
- [TimescaleDB](https://github.com/timescale/timescaledb) — Postgres extension for time-series data with hypertables and continuous aggregates. · area: databases-orms
- [satellite.js](https://www.npmjs.com/package/satellite.js) — Computes satellite positions from TLE orbital data in JavaScript. · area: utilities
- [three](https://www.npmjs.com/package/three) — Three.js 3D library used for the interactive globe. · area: frontend-ui
- [Next.js](https://www.npmjs.com/package/next) — React framework used for the tracker's frontend. · area: web-frameworks
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent that built the app. · area: ai-llm

## Worth learning next

- Model a high-write time-series table in Postgres (partitioning by time, rollup tables or TimescaleDB continuous aggregates) for something like webhook or event telemetry.
- Write a full-stack "one prompt" spec for a coding agent and compare it with iterating in small steps.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-build-a-real-time-satellite
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ecd9583d66303a)
