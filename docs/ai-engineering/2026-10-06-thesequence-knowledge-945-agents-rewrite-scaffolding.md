---
title: "The Sequence Knowledge - Issue 945: Learning RSI: Agents that Rewrite their Own Scaffolding"
source: "TheSequence"
date: 2026-10-06
topic: ai-engineering
tags: [coding-agents, self-improvement, agent-scaffolding, swe-bench]
link: "https://thesequence.substack.com/p/the-sequence-knowledge-issue-945"
gmail_thread: "1a110f13e7c5a96c"
---

## Summary

Part of TheSequence's series on recursive self-improvement (RSI), looking at agents that rewrite their own scaffolding. It opens with the Darwin Gödel Machine from Sakana and Jeff Clune's lab, an agent that edited its own code over about eighty iterations. Free preview only; the email stops after the introduction.

## Key takeaways

- Left alone, the Darwin Gödel Machine added to its own codebase what a senior engineer would hand a new hire: better file viewing, a patch-validation step before submitting a fix, generating and ranking several candidate solutions instead of shipping the first, and a running history of what was tried and why it failed.
- Those self-made scaffolding changes took it from 20% to 50% on SWE-bench and from 14% to 31% on Polyglot, with no change to the underlying model.
- The author's framing: the self-improving agent exists, but it behaves like a mechanic tuning its tools rather than a runaway intelligence, and what it chose to fix is the real finding.
- Practical reading for agent builders: validation before submit, multiple candidates with ranking, and memory of failed attempts are high-leverage harness features.

## Worth learning next

- Agent harness design: patch validation, best-of-n sampling and failure memory
- How SWE-bench and Polyglot measure coding agents

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-knowledge-issue-945
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a110f13e7c5a96c)
