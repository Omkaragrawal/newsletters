---
title: "How Hims & Hers Uses Evals to Let AI Talk to Patients"
source: "Product Growth (Aakash Gupta)"
date: 2026-12-02
topic: ai-engineering
tags: [evals, llm-as-judge, guardrails, agents, regulated-industries]
link: "https://www.news.aakashg.com/p/evals-llm-judge"
gmail_thread: "1a2341f20b9e6650"
---

## Summary

Podcast notes with the Hims & Hers CPO on putting an AI agent in front of patients in a regulated setting, plus the author's own attempt at building a live LLM judge. The core loop: clinical protocols versioned like code, a rubric that turns soft qualities like warmth into testable criteria, a live judge that checks every reply before the user sees it, and a daily human triage of flagged conversations.

## Key takeaways

- Treat domain rules as code: clinical protocols are committed to git, changes are reviewed like any commit, and evals are written from them.
- A protocol-only agent felt cold; a nine-dimension personalisation rubric made tone measurable so engineers could build against it.
- Online evals matter as much as offline ones: a live LLM judge sits between the agent and the customer and gates every response.
- A daily standup (with legal and clinical partners) triages what the judge flagged; evals are an ongoing process, not a one-off.
- Humans stay in the loop for every diagnosis and prescription; the agent hands off with an AI summary and takes the thread back. Reported early results: about 80% of conversations resolved without a human, 3x engagement (still experimental).
- Building a judge: define expert-level violations first, then test against planted bad and good replies. Disagreements exposed both a wrong answer key and an over-strict rubric, which is the useful output of the exercise.

## Links

- [Full podcast episode on YouTube](https://youtu.be/OSnO198v4HA) — Aakash Gupta's hour-long interview with the Hims & Hers CPO on an app where an AI agent and doctors share one chat, clinical protocols kept in Git as code, and a live LLM judge that scores each reply before a patient sees it; it also covers how she hires AI PMs.
- [Hims & Hers](https://www.himsandhershealth.com/) — The company's home page: a NYSE-listed consumer health business offering telehealth care across the US to more than 2.9 million subscribers.
- [The new Hers app](https://news.hims.com/newsroom/hims-hers-doctor-led-ai-native-care-experience) — Press release on the rebuilt Hers app that puts members, their providers, care teams and AI in one ongoing conversation, starting with weight-loss care and a free smart scale that syncs progress data.

## Packages and tools

- [Git](https://git-scm.com) — Hims & Hers keeps its clinical protocols in git so changes are reviewed and versioned like code. · area: devops-infra
- [Braintrust](https://www.braintrust.dev) — Evals platform pointed to for hands-on practice through a linked interview. · area: observability
- [Arize](https://arize.com) — LLM observability and evals platform, also pointed to for practice. · area: observability

## Worth learning next

- Implementing an LLM-as-judge guardrail in a Node.js request path with latency and fallback budgets.
- Calibrating judges against human labels (agreement rates, false-positive review).

## Source

- Issue on the web: https://www.news.aakashg.com/p/evals-llm-judge
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2341f20b9e6650)
