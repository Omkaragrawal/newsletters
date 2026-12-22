---
title: "Why GLM 5.3 refused AI-generated data for math"
source: "newline"
date: 2026-10-08
topic: ml-fundamentals
tags: [pretraining, training-data, open-models, code-models]
link: ""
gmail_thread: "1a1182533058d8b1"
---

## Summary

A short breakdown of how the GLM 5.3 base model's 28.5-trillion-token pretraining set was built, pointing to a longer YouTube deep dive. The team used only human-written material for math and science, added a filter that rescues rare facts from low-quality web pages, and built per-language code filters plus fill-in-the-middle training. The data mix percentages and the data itself were never published.

## Key takeaways

- For math and science, where one wrong step breaks everything after it, GLM used only real human-written data and no synthetic data from bigger models.
- Besides the usual "keep pages that read well" filter, a second filter trained on Wikipedia scans the low-quality pile and rescues weak pages that contain a rare real fact.
- Separate code-quality filters for smaller languages (Scala, Swift, Lua) aim to avoid a model that is great at Python and average elsewhere.
- Fill-in-the-middle training (predict a gap using the code before and after) is the skill a model needs to edit existing codebases rather than write from scratch.
- The report only says the mix is "roughly balanced across four domains" and Z.ai never released the data, which limits how open the model really is.

## Links

- GLM 5.3 Deconstructed: How an Open Model Took the Crown — newline's YouTube video with the full breakdown (only a tracking link in the email). (not read: from issue text)

## Worth learning next

- Fill-in-the-middle objectives and why they matter for coding agents that edit files.
- How open-weight model reports disclose (or don't) their training data.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1182533058d8b1)
