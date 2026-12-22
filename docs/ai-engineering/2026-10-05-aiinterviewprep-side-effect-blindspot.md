---
title: "AI Agent Engineering Interview #16 - The Side-Effect Blindspot"
source: "AI Interview Prep"
date: 2026-10-05
topic: ai-engineering
tags: [computer-use-agents, evals, guardrails, agent-safety, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-16"
gmail_thread: "1a10b2ba6cb32572"
---

## Summary

An interview question: a computer-use agent is told to add a blue mug under $20 to the cart but not check out, and the outcome check passes because the mug is in the cart. The post explains that outcome checks miss side effects, and how to enforce "don't" constraints both in evals and at runtime.

## Key takeaways

- An outcome check proves the goal state exists, not that nothing else changed; a prompt saying "do not check out" is a request, not a guarantee.
- In evals, split each instruction into goal predicates (mug in cart, price under $20) and invariants (zero orders, no payment call, address and saved cards untouched), snapshot backend state before and after, and fail on any unexpected mutation.
- Report the constraint-violation rate as its own metric so a 90% success rate cannot hide a 5% "accidentally bought it" rate; put the forbidden action on the happy path (a big Buy Now button) to test it.
- At runtime prevent rather than detect: tier actions into reads, reversible writes and irreversible commits (pay, send, delete, submit) and gate commits outside the model with a policy check or human confirmation.
- Many violations are grounding errors, not disobedience: resolve click coordinates to the real DOM or accessibility element before executing, and block payment endpoints at the network layer as a backstop.

## Worth learning next

- State-diff test harnesses for backend side effects (database snapshots before and after)
- Human-in-the-loop approval gates for irreversible agent tool calls

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-16
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10b2ba6cb32572)
