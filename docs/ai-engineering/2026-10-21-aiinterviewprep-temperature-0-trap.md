---
title: "Advanced NLP Interview #7 - The Temperature 0 Trap"
source: "AI Interview Prep"
date: 2026-10-21
topic: ai-engineering
tags: [tool-calling, determinism, interview-prep, reliability, decoding]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-26-the-temperature"
gmail_thread: "1a15de81ec28fdbe"
---

## Summary

An agent makes different tool calls on identical inputs and a teammate proposes setting temperature to 0. The issue argues this hides the symptom: the variance was a signal of model uncertainty. Greedy decoding turns a flaky bug into a consistent one, isn't guaranteed to find the most likely sequence, and isn't even deterministic in production. The better answer treats disagreement across samples as data and makes the system safe whichever tool the model picks.

## Key takeaways

- Determinism is not correctness: if the model puts 55% on the wrong tool, sampling is wrong 55% of the time and greedy is wrong 100% of the time.
- Greedy picks the best token at each step, which is not the same as the most probable full sequence; for tool calls the first few tokens choose the tool.
- Temperature 0 is not deterministic in serving: batch size changes the reduction order in GPU kernels, floating-point addition isn't associative, and near-tied tokens can flip (most stacks don't guarantee batch invariance).
- "Identical inputs" often aren't: timestamps in the system prompt, retrieval order and earlier tool outputs all vary.
- Instead: sample N times at temperature above 0 and route or ask a clarifying question when calls disagree (self-consistency), constrain outputs to valid schemas, gate irreversible side effects behind validation, and log prompt, model version and tool outputs for replay.

## Links

- [Advanced NLP Interview #7 - The Temperature 0 Trap](https://aiinterviewprep.substack.com/p/advanced-nlp-interview-26-the-temperature) — The post itself, which cites no outside sources. It explains why greedy decoding makes a wrong tool choice consistent rather than correct, why batching breaks determinism on GPUs, and why disagreement across samples should be used as an uncertainty signal.

## Worth learning next

- Batch-invariant inference and why LLM outputs vary across runs
- Self-consistency sampling as an uncertainty signal for agent actions

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-26-the-temperature
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15de81ec28fdbe)
