---
title: "Week in Review: New Year, New Editor, New Stack"
source: "The New Stack"
date: 2026-01-09
topic: devops-observability
tags: [digest, platform-engineering, incident-management, postgres, webassembly, agent-observability]
link: "https://info.thenewstack.io/weekly-update-issue-502"
gmail_thread: "19ba3162c93f11e9"
---

## Summary

Issue 502 of The New Stack's weekly review introduces Nick Lucchesi as the new editor-in-chief and rounds up the week's most-read pieces around four verbs: ditching (frameworks for vanilla JS), merging (AI with platform engineering), running (Python in the browser with Pyodide) and building (agents and their metadata). It also links a Postgres-for-AI opinion piece, five incident-management lessons from 2025, and a sponsored Makers episode on Nutanix and multi-infrastructure operations. A quoted IBM interview makes the point that veteran ops engineers' tribal knowledge can't be replaced simply by hiring more people.

## Key takeaways

- Incident response: don't let the most technical engineer also run coordination; split incident commander and debugger roles, and treat alert fatigue as a design flaw (group, filter and route alerts) rather than an on-call problem.
- Agent traces (tool calls, reasoning, confidence scores, token usage) are worth storing as first-class data: one team found an agent failing because it queried the wrong database field, visible only in the trace.
- Postgres as one store for transactions, analytics and vectors (pgvector) is gaining ground for AI apps; copy-on-write branches for test environments are a key feature (the argument comes from a vendor, so read it critically).
- Platform engineering is becoming the safe on-ramp for AI tools: an internal platform with optional non-security features and real listening to developers beats mandates.
- Pyodide runs full CPython (with NumPy, Pandas, Matplotlib) in the browser via WebAssembly, at the cost of downloading the whole runtime to the client.

## Links

- [Nick Lucchesi takes helm at The New Stack](https://thenewstack.io/nick-lucchesi-takes-helm-at-the-new-stack/) — The former Laptop Magazine editor-in-chief replaces Heather Joslyn from January 5, 2026, starting with a listening tour and more emphasis on timely news alongside in-depth pieces.
- [How Nutanix Is Taming Operational Complexity](https://thenewstack.io/how-nutanix-is-taming-operational-complexity/) — Sponsored Makers podcast with Nutanix's Deepak Goel on skills gaps and running VMs and containers side by side across infrastructures, with platform engineering as the answer and Nutanix Data Services for Kubernetes 2.0 as the product angle.

### Reader favorites

- [Why Developers Are Ditching Frameworks for Vanilla JavaScript](https://thenewstack.io/why-developers-are-ditching-frameworks-for-vanilla-javascript/) — Framework churn, growing bundles and relearning fatigue push frontend devs back to plain JS; native Fetch, web components and ES modules cover much of what frameworks gave, and AI tools favour simpler code. Frameworks become optional, not gone.
- [In 2026, AI Is Merging With Platform Engineering. Are You Ready?](https://thenewstack.io/in-2026-ai-is-merging-with-platform-engineering-are-you-ready/) — Internal developer platforms as the safe foundation for AI adoption; productivity depends on how leaders manage adoption, with a user-centric approach and optional non-security features.
- [Run Real Python in Browsers With Pyodide and WebAssembly](https://thenewstack.io/run-real-python-in-browsers-with-pyodide-and-webassembly/) — Tutorial: load Pyodide from a CDN, call `pyodide.runPython()`, use `from js import document` to touch the DOM, and build a one-file CSV explorer; the trade-off is downloading the full CPython runtime.
- [Is Agentic Metadata the Next Infrastructure Layer?](https://thenewstack.io/is-agentic-metadata-the-next-infrastructure-layer/) — Argues agent traces and confidence data should be treated as infrastructure: Snorkel AI found a wrong-field query in a trace, Adeptia used low confidence and retries to spot a domain knowledge gap. Tooling and ownership are still immature.
- [Why AI Workloads Are Fueling a Move Back to Postgres](https://thenewstack.io/why-ai-workloads-are-fueling-a-move-back-to-postgres/) — Bursty parallel AI workloads, vector search and environment cloning strain managed databases like RDS; proposes Postgres with pgvector, bring-your-own-cloud on local NVMe, and copy-on-write branching (Vela, Neon, Supabase). Written by a vendor CEO.
- [5 Incident Management Lessons To Carry Into 2026](https://thenewstack.io/5-incident-management-lessons-to-carry-into-2026/) — Separate coordination from debugging, automate toil but keep humans on high-impact calls, learn from every incident and automate the fix, treat alert fatigue as a design flaw, and extend incident practice to support, security and business ops.

## Packages and tools

- [Pyodide](https://pyodide.org/) — CPython compiled to WebAssembly so Python and C-extension libraries run in the browser. · area: runtime
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension for vector similarity search, cited as the reason Postgres can serve AI retrieval workloads. · area: databases-orms
- [Neon](https://neon.com/) — Serverless Postgres with copy-on-write branching, named for fast test and AI experiment environments. · area: databases-orms
- [Supabase](https://supabase.com/) — Postgres platform named among branching-capable options. · area: databases-orms
- [Nutanix Data Services for Kubernetes](https://www.nutanix.com/) — Nutanix's Kubernetes data services, version 2.0 mentioned in the sponsored Makers episode. · area: devops-infra

## Worth learning next

- Incident roles (incident commander vs investigator) and alert grouping for a small backend team's on-call.
- Logging agent traces (tool calls, token usage) alongside normal request logs in Node.js services.
- Postgres branching for preview environments and pgvector for small RAG features before adding a separate vector DB.

## Source

- Issue on the web: https://info.thenewstack.io/weekly-update-issue-502
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ba3162c93f11e9)
