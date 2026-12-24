---
title: "Karpathy's Agentic Engineering Finally Has Proper Tooling"
source: "Daily Dose of Data Science"
date: 2026-06-29
topic: ai-engineering
tags: [agentic-engineering, google-adk, agent-evals, agentic-rag, agent-skills, cloud-run]
link: "https://blog.dailydoseofds.com/p/karpathys-agentic-engineering-finally"
gmail_thread: "19f10a105fe42d49"
---

## Summary

A Google Cloud-sponsored walkthrough of Agents CLI, which installs seven skills into any coding agent (Claude Code, Cursor, Codex, Antigravity) so it can scaffold, evaluate and deploy Google ADK agents from plain-language prompts. It frames this against Karpathy's Sequoia Ascent 2026 definition of agentic engineering (spec design, eval loops and security oversight as what separates production agent work from vibe coding). Six prompts take a RAG knowledge assistant from an empty folder to production: scaffold from the ADK agentic_rag template, test in the local ADK web UI, generate and run a 20-case eval suite, deploy to Agent Runtime with Cloud Trace on, and register it in Gemini Enterprise so others in the org can find it. Read it as a vendor tutorial, but the eval step is useful on its own.

## Key takeaways

- Run an eval suite before deploying, split by failure mode: here 6 retrieval cases, 5 "should refuse" cases with no answer in the corpus, 5 multi-hop and 4 citation-accuracy cases; the post cites Karpathy's figure that 89% of teams running agents have observability but only 52% have evals.
- A single permissive line in a system prompt can cause hallucination: the eval traced answers that mixed in general knowledge to an instruction allowing the agent to answer simple questions without its tools; deleting it fixed the problem while citation accuracy stayed at 1.00.
- Test the "no answer" path explicitly: ask something outside the corpus and check the agent says it can't answer from the documents instead of guessing.
- The coding agent improved the template on its own: it noticed agentic_rag lacked citations, rewrote the instruction to require inline, grounded citations and changed the retriever to return source IDs.
- An agent nobody can find is wasted: registering it in an internal catalogue with IAM-based access is what turns a builder's prototype into a shared tool.

## Links

- [Agents CLI](https://github.com/google/agents-cli) — Apache-2.0 CLI plus skills that teach coding assistants to build, evaluate and deploy agents on Google Cloud; install with `uvx google-agents-cli setup` or just the skills with `npx skills add google/agents-cli`; skills cover workflow, ADK code, scaffolding, evaluation, deployment, publishing to Gemini and observability.
- [ADK documentation](https://google.github.io/adk-docs/) — Docs for Google's Agent Development Kit used for the agent. (not read: fetch limit)
- [Gemini Enterprise Agent Platform](https://cloud.google.com/products/gemini-enterprise-agent-platform) — Google Cloud's platform for running, governing and sharing agents, including Agent Runtime and Gemini Enterprise registration. (not read: fetch limit)

## Packages and tools

- [Agents CLI](https://github.com/google/agents-cli) — Injects seven ADK lifecycle skills into coding agents; scaffolds, evaluates (LLM-as-judge) and deploys ADK agents. · area: ai-llm
- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's open-source agent framework; provides the agentic_rag template and local web UI. · area: ai-llm
- [Cloud Run](https://cloud.google.com/run) — Serverless container platform, one of the deployment targets. · area: devops-infra
- [Cloud Trace](https://cloud.google.com/trace) — Distributed tracing enabled by default on deployed agents. · area: observability

## Worth learning next

- Designing an eval set for a RAG feature by failure category (retrieval, refusal, multi-hop, citation) and running it in CI before each deploy.
- Prompt-level regression testing: how one instruction line changes hallucination rates, and how to catch it.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/karpathys-agentic-engineering-finally
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f10a105fe42d49)
