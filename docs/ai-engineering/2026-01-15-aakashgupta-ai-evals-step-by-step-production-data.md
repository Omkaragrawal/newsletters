---
title: "How to Do AI Evals Step-by-Step with Real Production Data | Tutorial by Hamel Husain and Shreya Shankar"
source: "Product Growth (Aakash Gupta)"
date: 2026-01-15
topic: ai-engineering
tags: [ai-evals, error-analysis, llm-as-judge, observability, ai-product]
link: "https://www.news.aakashg.com/p/hamel-shreya-podcast-2"
gmail_thread: "19bc06d67b53fd4e"
---

## Summary

A podcast plus written guide in which two well-known eval teachers walk through their full eval process on real, anonymised traces from Nurture Boss, an AI assistant that handles property-management leads over SMS, voice, email and chat. The method is: collect traces, do error analysis by hand on about 100 of them, group the notes into categories (axial coding), count them, then build binary LLM judges for the biggest categories and validate them against the human labels with TPR and TNR. It also covers when a plain code check beats an LLM judge and the mistakes teams make most often.

## Key takeaways

- Do error analysis before building any judge: read ~100 traces in about an hour, jot one quick note per problem (expect 40-50 errors), cluster the notes into 5-6 specific categories, then count them; the counts tell you what to fix first.
- Make LLM judges binary (pass/fail) with three prompt parts: what counts as a failure, what explicitly does not, and an output format of true/false only. 1-5 scales are harder to validate and decisions are binary anyway.
- Never validate a judge on raw agreement: if failures are 10% of traces, an always-pass judge scores 90%. Measure TPR (failures caught) and TNR (passes confirmed) separately and iterate until both are above 80%, ideally 90%.
- Rule for picking the eval type: if the check can be written as an if/else (markdown in an SMS, the right tool name, required params, length), use code; use an LLM judge only for judgment calls (handoff policy, tone, faithfulness to retrieved docs). A typical suite is 2-3 code evals plus 1-2 LLM evals.
- A trace should hold the system prompt, user turns, tool calls and results, and the final answer; any logging works (CSV/JSON files, an APM you already pay for, or a home-made viewer) as long as you can annotate traces.
- Generic metrics like "helpfulness" miss application-specific bugs (connected vs. disconnected bathroom); the domain owner, not an outsourced reviewer, should do the error analysis.

## Links

- [Episode on YouTube](https://youtu.be/J7N9FMouSKg) — Video version of the eval walkthrough. (not read: failed)
- [How to build AI products](https://www.news.aakashg.com/p/how-to-build-ai-products) — Argues AI should be built into core workflows rather than bolted on, using Attio's CRM as the example and a three-part framework (democratise experimentation, bake AI in, build invisible infrastructure).
- [AI evals](https://www.news.aakashg.com/p/ai-evals) — Intro to evals for PMs as an analyse, measure, improve cycle that targets comprehension, specification and generalisation gaps; most of the steps are behind the paywall. (not read: paywall)
- [AI testing](https://www.news.aakashg.com/p/ai-testing) — Why non-deterministic AI features break classic testing; one team's AI feature builds took 4 hours vs 15 minutes for normal features before they cut them to 20 minutes. Framework itself is paywalled. (not read: paywall)
- [LLM judges for PMs](https://www.news.aakashg.com/p/ai-pm-llm-judge) — Case for using one LLM to grade another at scale; the actual judge-building playbook is paywalled. (not read: paywall)
- [AI agents for PMs](https://www.news.aakashg.com/p/ai-agents-pms) — No-hype primer on agents, from using consumer agents to building no-code ones; cut off before the list of agents to build. (not read: paywall)
- [AI product strategy](https://www.news.aakashg.com/p/ai-product-strategy) — Four traps of AI strategy ("sprinkle some AI on it" among them) and the alternative: start with a real user problem, treat proprietary data as the moat, design for human-AI collaboration. Framework paywalled. (not read: paywall)
- [AI prototype to production](https://www.news.aakashg.com/p/ai-prototype-to-production) — Guide for solo founders to take vibe-coded prototypes to production; the five steps are paywalled. (not read: paywall)
- [Full transcript of this episode](https://www.aakashg.com/hamel-shreya-ai-evals-step-by-step/) — The complete masterclass transcript: about 100 traces reviewed, roughly 40 distinct errors grouped into categories, binary judges validated with TPR/TNR.
- [AI PM observability](https://www.news.aakashg.com/p/ai-pm-observability) — Why tracing is needed beside evals; one fintech team lost two weeks to a stray "be aggressive" string in a prompt. Setup guide paywalled. (not read: paywall)
- [Prompt engineering](https://www.news.aakashg.com/p/prompt-engineering) — Argues PMs should own system prompts; a shorter prompt cut a sample cost from $3,000 to $706 a day at 100,000 calls. Rest paywalled. (not read: paywall)
- [AI foundations for PMs](https://www.news.aakashg.com/p/ai-foundations-for-pms) — Long primer from transistors and neural networks to LLMs and AGI timelines; mostly paywalled. (not read: paywall)
- [Carl Vellotti on Claude Code](https://www.news.aakashg.com/p/carl-vellotti-podcast-2) — Episode on reusable Claude Code workflows with MCPs, Skills and GitHub; prefers fixed workflows to full agents, citing ~5,000 vs ~90,000 tokens (18x).
- [Marily Nika's AI PM tool stack](https://www.news.aakashg.com/p/marily-nika-podcast) — A Google AI PM's six daily tools (AI Studio, Opal, NotebookLM, Perplexity, a custom PRD GPT, Fireflies) and the advice to prototype before writing long PRDs.
- [Pawel Huryn on n8n for PMs](https://www.news.aakashg.com/p/pawel-huryn-podcast2) — Episode page for an n8n workflow masterclass; the written guide is paywalled. (not read: paywall)

## Packages and tools

- [Braintrust](https://www.braintrust.dev) — Eval and observability platform used to show and annotate traces · area: observability
- [LangSmith](https://www.langchain.com/langsmith) — Tracing and eval platform that supports notes on traces · area: observability
- [Arize](https://arize.com) — LLM observability and eval platform that supports trace annotation · area: observability
- [Datadog](https://www.datadoghq.com) — General APM that can hold LLM traces if you already pay for it · area: observability

## Worth learning next

- Run a one-hour error analysis on 100 real traces from an LLM feature you own, then write one binary judge and measure its TPR/TNR against your labels.
- Instrument an agent pipeline (e.g. OpenTelemetry spans for each LLM and tool call) so traces can be reviewed and labelled.

## Source

- Issue on the web: https://www.news.aakashg.com/p/hamel-shreya-podcast-2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc06d67b53fd4e)
