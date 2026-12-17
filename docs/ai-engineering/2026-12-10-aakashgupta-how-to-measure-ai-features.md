---
title: "How to Measure Your AI Features, with Sumit Chauhan, EVP of Microsoft Office"
source: "Product Growth (Aakash Gupta)"
date: 2026-12-10
topic: ai-engineering
tags: [evals, llm-as-judge, ai-product, metrics, ai-agents]
link: "https://www.news.aakashg.com/p/excel-agent-ship-decision"
gmail_thread: "1a26047ca50aa57a"
---

## Summary

A podcast write-up with Microsoft's head of Office product on how Copilot's Excel agent was measured and shipped. Excel Agent Mode launched at 57.2% on SpreadsheetBench while humans score 71.3%, because it beat every alternative users had. The post lays out where offline evals fit, a four-step way to build them, a floor/bar/ceiling ship rule, and the six metric families to watch after launch.

## Key takeaways

- Ship when the feature beats what users can use today, not when it matches humans: Excel's agent shipped at 57.2% vs an old-Copilot floor of 20%, a best-alternative bar of 46.6% and a human ceiling of 71.3%, then hill-climbed after launch.
- Evals are one input: offline evals, then the launch call, then online evals on production traces, then business metrics. The author's own eval said a rival plugin won, yet live usage favoured Copilot by a wide margin.
- Layer the evals: L1 single actions (a formula), L2 short chains, L3 whole jobs (a full reconciliation). Teams usually ace L1 and struggle at L2/L3.
- Match the grader to the task: code-based checks for factual outputs (spreadsheets, code), LLM judges with binary yes/no checks for taste (slides, tone).
- Calibrate the judge before trusting it: split human labels roughly 10-20% train, 40% dev, 40% unseen test, and keep a human grading about 1% or 10-20 live traces a day.
- Post-launch, read three numbers weekly: usage growth, retention, and thumbs-down rate (Excel's fell from about 30% to single digits). The full set is cost, quality, adoption, retention, satisfaction and value (the "take it away" test).

## Links

- [AI evals explained simply](https://www.news.aakashg.com/p/ai-evals-explained-simply) — Earlier first-principles episode on evals, including the daily human grading habit. (not read: from issue text)
- [Hamel and Shreya on evals](https://www.news.aakashg.com/p/hamel-shreya-podcast) — Theory episode with two well-known eval practitioners. (not read: from issue text)
- [Practical AI evals](https://www.news.aakashg.com/p/practical-ai-evals) — Implementation episode where the floor/bar/ceiling ship rule comes from. (not read: from issue text)
- [Evals with an LLM judge (healthcare example)](https://www.news.aakashg.com/p/evals-llm-judge) — Hims & Hers case with a multi-dimension warmth rubric. (not read: from issue text)
- [Braintrust breakdown](https://www.news.aakashg.com/p/ankur-goyal-podcast) — Episode behind the "evals are the new PRD" idea. (not read: from issue text)
- [Arize breakdown](https://www.news.aakashg.com/p/aparna-dhinakaran-podcast) — Episode on observability and evals tooling. (not read: from issue text)
- [Testing 7 spreadsheet AIs on 5 real jobs](https://www.aibyaakash.com/p/claude-sheets) — The author's own eval where one rival tool solved all five tasks and Copilot one. (not read: from issue text)
- [AI evals and production traces](https://www.news.aakashg.com/p/ai-evals) — Guide to online evals built from production traces. (not read: from issue text)
- [Error analysis episode](https://www.news.aakashg.com/p/hamel-shreya-podcast-2) — How to run error analysis on real traces. (not read: from issue text)
- [LLM judges for AI PMs](https://www.news.aakashg.com/p/ai-pm-llm-judge) — How to build and validate LLM judges. (not read: from issue text)
- [Vibe working: Agent Mode and Office Agent in Microsoft 365 Copilot](https://www.microsoft.com/en-us/microsoft-365/blog/2025/09/29/vibe-working-introducing-agent-mode-and-office-agent-in-microsoft-365-copilot/) — Microsoft's September 2025 launch post with the SpreadsheetBench scores. (not read: from issue text)
- [AI PM observability](https://www.news.aakashg.com/p/ai-pm-observability) — Guide where one query cost $0.47 and a model swap cut latency 72%. (not read: from issue text)
- [Metrics and experiments](https://www.news.aakashg.com/p/metrics-experiments) — The five-step adoption funnel from saw to sent. (not read: from issue text)
- [Full episode on YouTube](https://youtu.be/OrBOXb4EoX8) — The interview itself. (not read: from issue text)
- [Growth podcast transcripts](https://github.com/aakashg/growth-podcast-transcripts) — All podcast transcripts published on GitHub for readers to build on. (not read: from issue text)

## Packages and tools

- [SpreadsheetBench](https://github.com/RUCKBReasoning/SpreadsheetBench) — Benchmark of real spreadsheet tasks used as Excel's offline eval · area: ai-llm
- [Braintrust](https://www.braintrust.dev) — Eval and observability platform discussed in earlier episodes · area: observability
- [Arize](https://arize.com) — LLM observability and eval platform discussed in earlier episodes · area: observability

## Worth learning next

- Write a floor/bar/ceiling sheet for one LLM feature you own: dumb baseline, minimum the business accepts, best alternative, human score.
- Calibrating an LLM judge against human labels (train/dev/test split, agreement rate) before wiring it into CI.

## Source

- Issue on the web: https://www.news.aakashg.com/p/excel-agent-ship-decision
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26047ca50aa57a)
