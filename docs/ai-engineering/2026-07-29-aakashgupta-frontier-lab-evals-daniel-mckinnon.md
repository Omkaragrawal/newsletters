---
title: "How to Build Frontier-Lab Quality Evals with Daniel McKinnon, ex-PM at Meta, Google"
source: "Product Growth (Aakash Gupta)"
date: 2026-07-29
topic: ai-engineering
tags: [evals, llm-as-judge, ai-pm, eval-design, ai-product]
link: "https://www.news.aakashg.com/p/how-to-build-your-first-eval"
gmail_thread: "19faab5e788ae3aa"
---

## Summary

A podcast write-up with Daniel McKinnon, who wrote evals as a PM on Llama at Meta and on Gemini, on building a "cold-start" eval before a feature has any users or production data. Instead of mining traces, you build the eval from domain knowledge: describe the feature in one sentence, find the easiest case the model can solve (floor) and a case nothing can solve (ceiling), then have an LLM generate cases between them until you have about 100. It adds a binary pass/fail judge prompt, how to read a score by slices, and why eval writing is a differentiating skill for PMs.

## Key takeaways

- "Send me an eval, not a PRD": for open-ended AI features, a set of examples with correct answers is a clearer spec than prose, and it is directly runnable.
- Cold-start recipe: one-sentence problem statement, a project with your source material and instructions that return input, correct answer and how to check it; drop ambiguous cases with more than one defensible answer.
- Floor test: the easiest real case must pass on your chosen model, or the feature may not be feasible (you learn that in week one). Ceiling test: include cases you expect to fail, or the eval is already saturated and will never tell you anything.
- Fill the middle by binary search: give the model one easy solved case and one hard failed case and ask for 20 cases between them, varying named dimensions, repeating until about 100.
- Judge prompt: binary PASS only if substantive, format and scope criteria all hold; FAIL on any unsupported assertion or if unsure; return verdict, failed criterion and a one-line reason. Calibrate the judge against human labels once (about 30 minutes) before trusting it.
- A 50% score is rarely shippable as a whole: slice it, ship only the slices that pass about 80% with guardrails around the rest, and hand the failing slices to engineering or research as concrete targets.
- Offline evals are a bet that the offline score predicts online satisfaction; it isn't guaranteed, but it is the best predictor before launch.

## Links

- The issue links to Daniel McKinnon's "Show, Don't Tell" post, his blog, Gamow Labs, and the Claude Code and ChatGPT Work pages, all as tracking redirects. (not read: failed; no clean links in the email)
- [AI evals for PMs: everything you need to know](https://www.news.aakashg.com/p/ai-evals) — The newsletter's main guide to the error-analysis method of building evals from traces. (not read: fetch limit)
- [AI evals explained simply](https://www.news.aakashg.com/p/ai-evals-explained-simply) — Earlier episode introducing evals from first principles. (not read: fetch limit)
- [AI PM's guide to LLM judges](https://www.news.aakashg.com/p/ai-pm-llm-judge) — How to build and validate LLM-as-judge graders. (not read: fetch limit)
- Other "go deeper" episodes (evals in Claude Code with Aparna Dhinakaran, evals with Hamel Husain and Shreya Shankar, "Evals are the new PRD" with Ankur Goyal, the Excel and Braintrust/Arize walkthroughs) came only as tracking redirects. (not read: failed; no clean links in the email)

## Packages and tools

- [Codex](https://openai.com/codex/) — Used for the live eval-building demo; the method works in any assistant. · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Alternative tool for running the same eval-building steps. · area: ai-llm
- [Braintrust](https://www.braintrust.dev/) — Eval and observability platform covered in an earlier episode. · area: ai-llm
- [Arize](https://arize.com/) — LLM observability and eval platform covered in an earlier episode. · area: ai-llm

## Worth learning next

- Writing a small offline eval set and a binary LLM judge for an LLM-backed endpoint you own, and wiring it into CI.
- Judge calibration: measuring agreement between an LLM grader and human labels.

## Source

- Issue on the web: https://www.news.aakashg.com/p/how-to-build-your-first-eval
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19faab5e788ae3aa)
