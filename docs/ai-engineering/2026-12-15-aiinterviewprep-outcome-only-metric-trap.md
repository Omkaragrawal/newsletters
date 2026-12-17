---
title: "AI Agent Engineering Interview #71 - The Outcome-Only Metric Trap"
source: "AI Interview Prep"
date: 2026-12-15
topic: ai-engineering
tags: [prompt-optimization, evals, reward-hacking, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-71"
gmail_thread: "1a27710d249e9353"
---

## Summary

An interview scenario: a prompt optimizer builds few-shot demos by keeping every trace whose final label passes the metric, dev accuracy rises 6 points, and then reviewers find demos that reach the right label through nonsense reasoning. The answer is not to ship or to hand-delete the bad demos, but to fix the metric, because an outcome-only filter cannot tell sound reasoning from lucky guesses or shortcuts.

## Key takeaways

- Bootstrapped few-shot demos filtered only on the final label are reward hacking in prompt space: with 3 classes, a nonsense rationale still lands the right label about a third of the time and passes the filter.
- Demos steer the model more than the instruction does; the model copies the reasoning pattern, so unfaithful rationales teach it that reasoning is optional.
- A dev-set gain built on a shortcut can vanish as soon as production data looks different, and unfaithful traces stop being useful for debugging.
- Fix: add a faithfulness gate to the bootstrap metric (an LLM judge asking whether the rationale supports the label), re-optimize, and re-measure on dev plus a hard or ambiguous slice.
- Ship only if the gain survives with clean demos, and still review the final handful of demos by hand like code, since they go out with every request.

## Links

- [AI Agent Engineering Interview #71 - The Outcome-Only Metric Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-71) — The post itself, with no outbound links: the scenario, why outcome-only filtering fails, and a step-by-step fix.

## Packages and tools

- [DSPy](https://dspy.ai/) — Framework for programming and optimizing LLM pipelines, whose bootstrapped few-shot optimizers work the way the scenario describes · area: ai-llm

## Worth learning next

- DSPy optimizers (BootstrapFewShot, MIPRO) and how their metrics are defined
- Faithfulness metrics and LLM-as-judge calibration
- Building a hard-case eval slice for an LLM feature

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-71
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27710d249e9353)
