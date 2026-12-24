---
title: "#248: Building an AI-Ready SOC, part 1"
source: "SecPro"
date: 2026-08-21
topic: security
tags: [security-operations, siem, ai-security, least-privilege, rag, agent-identity]
link: "https://secpro.substack.com/p/248-building-an-ai-ready-soc-part"
gmail_thread: "1a0252b6b6f1e130"
---

## Summary

The first part of SecPro's series on building a Security Operations Centre that can actually use AI. The argument is that an AI SOC is not a tool purchase: AI exposes weak telemetry, fragmented systems and poor processes rather than fixing them. It walks through the foundations (complete, normalised telemetry; consistent asset IDs and timestamps; identity at the centre, including for the AI agents themselves; a RAG-ready security knowledge base), then how to adopt AI safely: fix workflows before automating them, start with one narrow high-volume workflow, keep analysts in charge and measure against a baseline. Part 3 is filed [here](2026-09-04-secpro-250-ai-ready-soc-part-3.md).

## Key takeaways

- AI cannot compensate for poor telemetry: better data beats more data, and duplicated or irrelevant logs raise cost while making investigations harder.
- Correlation across SIEM, EDR, NDR, identity and cloud tools depends on boring things: available APIs, consistent timestamps, useful metadata and one mapped asset identifier (not hostname here, IP there, internal ID elsewhere).
- Treat data normalisation as an architecture requirement; an LLM reading messy formats is not a substitute for predictable schemas, and autonomous agents recover from ambiguity far worse than analysts.
- Give each AI agent its own identity with narrow, logged permissions (read EDR telemetry, not change endpoint config) instead of a powerful shared service account an attacker could inherit.
- Turn scattered knowledge (critical systems, normal admin behaviour, service accounts, past incidents, detection logic, runbooks, threat intel) into a RAG knowledge base; outdated docs then become confidently wrong answers, so documentation is an operational asset.
- Automate information gathering (logs, intel, timelines, evidence summaries) before decision-making (disabling an executive's account, isolating a production server); don't speed up an eight-step workflow that exists only because two tools don't talk.
- Start with alert triage: AI gathers context and drafts a summary, an analyst validates and decides; measure time per alert, throughput, false-positive escalations and report time against a pre-AI baseline. A 50% time cut with unreliable conclusions is not a win.
- Analysts need AI literacy (hallucinations, plausible but wrong queries, prompt injection, embeddings, RAG) while keeping core skills in Windows internals, networking, auth and cloud.

## Links

- Least privilege applies to AI too — An earlier piece the issue links on applying least privilege to AI systems; its address is only in a Substack redirect. (not read: failed)

## Worth learning next

- Giving AI agents and service accounts scoped, auditable identities (AWS IAM roles per agent, short-lived credentials).
- Log normalisation schemas (OCSF, Elastic Common Schema) so backend service logs are useful to security tooling.

## Source

- Issue on the web: https://secpro.substack.com/p/248-building-an-ai-ready-soc-part
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0252b6b6f1e130)
