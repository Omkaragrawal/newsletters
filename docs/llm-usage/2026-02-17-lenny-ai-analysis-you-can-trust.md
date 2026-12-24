---
title: "How to do AI analysis you can actually trust"
source: "Lenny's Newsletter"
date: 2026-02-17
topic: llm-usage
tags: [hallucination, prompt-engineering, grounding, data-analysis, verification]
link: "https://www.lennysnewsletter.com/p/how-to-do-ai-analysis-you-can-actually"
gmail_thread: "19c6bdd3f2c860f2"
---

## Summary

A guest post by user researcher Caitlin Sullivan on getting trustworthy insights when LLMs analyse interviews and surveys. She explains why both data types are hard for models (interviews wander and contradict themselves; survey CSVs mix customer text with metadata and opaque column codes), compares Claude, Gemini/NotebookLM and ChatGPT for analysis, and sets out four failure modes: invented evidence, generic or primed insights, signal that doesn't inform the decision, and contradictory insights. The email cuts off partway (paid post); the first two failure modes and their fixes are covered in full.

## Key takeaways

- LLMs generate quotes rather than retrieve them, so "verbatim" output can be fabricated or a "Frankenstein" stitch of several statements, and even participant IDs and timestamps can be invented. Length caps like "≤12 words" make mash-ups much more likely.
- Fix part 1, quote rules in the prompt: start where the thought begins and run until it's complete, keep reasoning, hedges and emotion, cite participant and approximate time, never combine separate statements, split anything over three sentences.
- Fix part 2, a verification pass: ask the model to mark every quote VERIFIED, PARAPHRASE (with the real wording) or NOT FOUND, with its location. In the author's test most ChatGPT "quotes" were paraphrases.
- Models default to consensus themes and training priors (e.g. "price matters"), and mentioning a topic in the prompt biases coding toward it; minority signals and say/do tensions get lost.
- Context that actually steers interpretation has four parts: project scope and stakes, the business decision, product/domain context, and who each participant is. Tell the model which CSV columns are customer voice and which are metadata to ignore.
- Model fit from 100+ runs: Claude for thorough analysis with more quotes (verify that themes are well evidenced), Gemini for fewer, better-grounded themes and video, ChatGPT for packaging findings for stakeholders but least reliable for verbatim evidence.

## Worth learning next

- Apply the same generate-then-verify pattern to LLM features in a backend: check that extracted spans actually exist in the source before storing them.
- Evals for groundedness and citation accuracy in RAG pipelines.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/how-to-do-ai-analysis-you-can-actually
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c6bdd3f2c860f2)
