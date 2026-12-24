---
title: "How DoorDash Built a Testing System to Evaluate LLMs"
source: "ByteByteGo"
date: 2026-05-30
topic: ai-engineering
tags: [llm-evals, llm-as-judge, hallucinations, context-engineering, customer-support, case-study]
link: "https://blog.bytebytego.com/p/how-doordash-built-a-testing-system"
gmail_thread: "19e7986cb8da389c"
---

## Summary

The article walks through how DoorDash stopped guessing whether prompt changes to its support chatbot helped or hurt. It built a "simulation and evaluation flywheel": an offline simulator where an LLM plays the customer, grounded in profiles extracted from real support transcripts, plus an evaluation suite of 50+ LLM-as-judge checks. A single job trigger generates scenarios, runs multi-turn conversations against the bot with mock backend data, and grades them, so a change can be tested across hundreds of conversations in minutes. The main fix it enabled was a "case state" layer that condenses raw tool history before the bot replies, which cut hallucinations by about 90%.

## Key takeaways

- Too much raw context caused the hallucinations: dumping order history, delivery events and tool results into the window made the bot misread fields and invent refund policies; a structured "case state" summary of the relevant facts fixed most of it.
- The loop is fast enough to iterate on: 200+ simulated multi-turn conversations in under five minutes, with evaluation results right away, versus days of manual testing.
- The simulated customer is an LLM that checks each turn (was the issue addressed, is progress being made, is it going in circles) and only escalates after repeated unhelpful answers, which mirrors real behaviour better than scripted test messages.
- Judges are narrow and binary ("did the bot claim refund eligibility the policy forbids?"), exploiting the generator-verifier gap: verifying one behaviour is much easier than doing the whole job.
- Calibrate the judge against human labels: label a sample, compare, study mismatches, rewrite the eval prompt, repeat until agreement is high.
- Improvement is not monotonic (iteration 3 of 11 got worse), and the flywheel only catches failure modes someone has written an eval for, so human review of real conversations still starts each cycle; the cost of LLM-vs-LLM runs is also real.

## Links

- [DoorDash builds LLM conversation simulator (InfoQ)](https://infoq.com/news/2026/03/doordash-llm-chatbot-simulator/) — The article's main reference is DoorDash's own engineering post "A Simulation and Evaluation Flywheel to build LLM Chatbots at Scale"; its exact address could not be resolved from the email, so this news write-up of the same system is linked instead. Covers the transcript-grounded simulator, LLM judges and the hallucination reduction. (not read: fetch limit)

## Worth learning next

- Build a small offline eval harness for any LLM feature you own: a few transcript-derived scenarios, binary judge prompts, and a pass-rate chart per prompt change.
- Practise judge calibration: hand-label 50 outputs and measure agreement before trusting an automated grader in CI.
- Apply the "case state" idea in a Node.js agent: summarise tool results into a typed object before the final generation step.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-doordash-built-a-testing-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e7986cb8da389c)
