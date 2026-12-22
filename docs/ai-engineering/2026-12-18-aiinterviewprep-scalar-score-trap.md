---
title: "AI Agent Engineering Interview #73 - The Scalar Score Trap"
source: "AI Interview Prep"
date: 2026-12-18
topic: ai-engineering
tags: [prompt-optimization, agent-evals, dspy, interview-prep, observability]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-73"
gmail_thread: "1a288d709ec2c94d"
---

## Summary

An interview-style question: an OPRO-style prompt optimizer that only sees (prompt, score) pairs improves for three rounds and then stalls while the agent keeps failing the same way. The answer is that a single score tells the optimizer that a prompt is bad but never why. Reflective optimization in the style of GEPA feeds the optimizer execution traces, textual feedback and per-task results, and the post lists what that costs in tokens, metric engineering, tracing and prompt bloat.

## Key takeaways

- A scalar eval score is a lossy summary: squeezing 200 rollouts into "0.62" throws away the tool calls and outputs that explain failures, so an optimizer working from it can only reword and hope, like fixing tests when CI prints only "62% passed".
- Give the optimizer execution traces (inputs, reasoning, tool calls, outputs), textual feedback from the metric ("date not in ISO 8601") and per-task results instead of an average.
- GEPA-style loop: run a candidate on a minibatch, let the LLM read the failures and make a targeted prompt edit, keep a Pareto frontier (any candidate best on at least one task survives), and gate new candidates on beating their parent and then a full eval.
- Costs: reflection calls packed with traces overflow context (so you sample 3 to 5 truncated examples), the feedback function becomes real spec work, multi-step pipelines need per-module tracing for credit assignment, and reflection tends to bloat prompts and overfit the minibatch.
- The trade is still worth it: each iteration costs more, but far fewer are needed; the GEPA paper reports much faster improvement per rollout than GRPO.

## Links

- [AI Agent Engineering Interview #73 - The Scalar Score Trap](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-73) — The post itself (no outbound links): why scalar scores stall prompt optimizers and what reflective optimization costs.

## Packages and tools

- [DSPy](https://dspy.ai/) — Framework for programming and optimizing LLM pipelines; GEPA-style reflective prompt optimization is associated with it (named in the post's tags). · area: ai-llm

## Worth learning next

- Design an eval for an LLM feature in a Node.js service that returns textual failure reasons per case, not just pass/fail.
- Trace capture per pipeline step (OpenTelemetry spans for each LLM and tool call) so failures can be attributed to one module.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-73
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a288d709ec2c94d)
