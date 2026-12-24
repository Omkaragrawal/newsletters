---
title: "15 powerful techniques to become good at prompting"
source: "The System Design Newsletter"
date: 2026-03-06
topic: llm-usage
tags: [prompting, chain-of-thought, react, rag, prompt-chaining]
link: ""
gmail_thread: "19cc2b32b929507a"
---

## Summary

A quick reference of the common prompting techniques, each with a one-line idea, when to use it and a tiny example prompt. It moves from everyday basics (zero-shot, few-shot, role, instruction and format prompting) to multi-step and reasoning techniques (prompt chaining, RAG, chain-of-thought, self-consistency, reflection, ReAct, tree of thoughts, least-to-most) and ends with meta prompting. Much of the mail is a subscription offer; the list itself is the useful part (the title says 15, the list has 14).

## Key takeaways

- For machine-readable output, use format prompting: name the exact keys and say "no extra text outside JSON", then validate the result in code.
- Few-shot prompting with about three examples is the cheapest way to get consistent labels or a house style.
- Prompt chaining (summarise, then bullet, then post) turns one fragile prompt into small steps whose outputs you can check and retry one by one.
- Self-consistency (run the same prompt several times, take the majority answer) buys accuracy on high-stakes reasoning at the cost of more tokens.
- ReAct interleaves thought, tool action and observation, which is the basic loop behind tool-using agents.
- Tree of thoughts and least-to-most both decompose hard problems: generate and score several approaches, or solve simpler sub-problems in order.
- Meta prompting lets the model draft or refine prompts for you, and reflection has it critique and rewrite its own answer.

## Links

- No content links in the issue (only subscription-offer links, which are excluded).

## Worth learning next

- Structured outputs in practice: JSON schema or tool-call output plus validation (for example with zod) in a Node.js service.
- How ReAct-style loops are implemented in agent frameworks and where they fail (loops, tool errors).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc2b32b929507a)
