---
title: "Is AI immune to groupthink?"
source: "Exponential View"
date: 2026-06-17
topic: llm-usage
tags: [multi-agent, llm-evals, model-diversity, prompting]
link: "https://www.exponentialview.co/p/is-ai-immune-to-groupthink"
gmail_thread: "19ed54f6987c19e6"
---

## Summary

Azeem Azhar hands over to Rohit Krishnan (Strange Loop Cannon), who tested whether "LLM councils" (several models answer, then one blends, peer-reviews or picks) really keep the best of each model. He split answers to 16 open-ended prompts (8 strategy, 8 writing) into small idea "cards", clustered them, and had two blind judges rate ideas that only one model produced. Councils read better but drop most of the good lone ideas, and peer review leans toward ideas several models shared, echoing the "hidden profile" problem in human group decisions. His fix is to extract, store and rank each answer's best ideas explicitly before writing the final answer: better, but slower and costlier.

## Key takeaways

- A blended council kept only about a quarter of the high-value ideas that appeared in a single model's answer; roughly three quarters were lost even though blind judges rated them useful and non-obvious.
- Peer review did not fix this (24% vs 22% survival for lone ideas) and acted as a consensus detector: shared ideas survived about a third of the time vs a quarter for lone ones.
- Simply picking the best single answer kept about 37% of lone good ideas, more than blending did.
- Councils smooth out "spiky" points of view the way human committees do (Stasser and Titus's biased sampling of shared information).
- To keep minority ideas, gather and rank each answer's ideas explicitly before synthesis ("loss-audited" synthesis kept about 3x as many lone ideas, at higher cost).
- Council topology changes what you get, so eval your own setup on your own problems instead of copying someone else's.

## Links

- [Autoresearch and the experimental society](https://www.exponentialview.co/p/autoresearch-and-the-experimental-society) — Azhar's earlier post on AutoBeta, his autoresearch loop for knowledge work that uses a panel of synthetic judges as its scoring oracle (also filed: [note](../llm-usage/2026-04-02-exponentialview-autoresearch-experimental-society.md)).
- [LLM councils show groupthink (Strange Loop Cannon)](https://www.strangeloopcanon.com/p/llm-councils-show-groupthink) — The original essay this issue republishes.
- [Agent, know thyself, and bid accordingly (MarketBench)](https://www.strangeloopcanon.com/p/agent-know-thyself-and-bid-accordingly) — A benchmark asking models to predict their own chance of solving a coding task and its token cost; they're badly calibrated (stated confidence 61-93% vs real pass rates of about 75-81%) and underestimate tokens.
- [karpathy/llm-council](https://github.com/karpathy/llm-council) — Local web app that fans a query out to several models via OpenRouter, has them anonymously rank each other, and lets a "chairman" model write the final answer.
- [Who audits the auditors?](https://www.strangeloopcanon.com/p/who-audits-the-auditors) — AI auditors can be argued out of correct findings once the audited model may respond; in 150 cases false compliance appeared that way, and an integrity reminder halved it (about 11% to 5%) without removing it.
- [strangeloopcanon/ai_committee_brain](https://github.com/strangeloopcanon/ai_committee_brain) — The experiment harness: compares council synthesis methods and a loss-audited method that tracks and restores dropped ideas, keeping about three times as many lone high-value ideas.
- [Stasser and Titus (1985), pooling of unshared information in group decisions](https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/vorlesungkommunikation/stasser_titus_unsharedinfogroupdisc_jpsp1985.pdf) — Classic study: groups mostly chose the candidate an initial plurality favoured rather than the one the pooled evidence supported, and discussion reinforced biased views.
- [When aligned agents build misaligned organizations](https://www.strangeloopcanon.com/p/when-aligned-agents-build-misaligned) — In a simulated company, truthful agents handing work to each other trimmed the record until it omitted an outage's cause and mis-stopped the SLA clock, and kept that story even after the evidence arrived; a single agent did not drift.
- [Homo Agenticus](https://www.strangeloopcanon.com/p/homo-agenticus) — Agents as a new economic actor: cheap, context-shaped, over-rule-bound, poorly self-aware and easily swayed, so groups of them need roles, shared ledgers, escalation paths and external checks.

## Packages and tools

- [llm-council](https://github.com/karpathy/llm-council) — Karpathy's multi-model council app: parallel answers, anonymous peer ranking, chairman synthesis via OpenRouter. · area: ai-llm
- [ai_committee_brain](https://github.com/strangeloopcanon/ai_committee_brain) — Research harness for measuring which ideas LLM councils keep or drop, including loss-audited synthesis. · area: ai-llm
- [OpenRouter](https://openrouter.ai) — Single API for many LLM providers, used by llm-council to query several models. · area: ai-llm

## Worth learning next

- Multi-agent debate and self-consistency techniques, and where they help vs hurt answer quality.
- Designing evals for open-ended outputs (idea extraction, blind pairwise judging) before adopting a multi-model pipeline.

## Source

- Issue on the web: https://www.exponentialview.co/p/is-ai-immune-to-groupthink
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed54f6987c19e6)
