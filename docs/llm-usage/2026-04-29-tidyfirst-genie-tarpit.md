---
title: "Genie Tarpit"
source: "Software Design: Tidy First?"
date: 2026-04-29
topic: llm-usage
tags: [ai-coding-agents, code-quality, optionality, software-design]
link: "https://tidyfirst.substack.com/p/genie-tarpit"
gmail_thread: "19dd978e36af5d39"
---

## Summary

Kent Beck plots code value on two axes: features (does it work now; the working region is narrow) and futures, also called flexibility or optionality (can you change it without breaking things; you can skimp on it for a while without noticing). Strong pre-AI teams sat upper right through tests, frequent integration, observability, readable code and pairing or thorough review; most teams "muddled" with mostly-working, hard-to-change software. Coding agents ("genies") naturally drift below and left of that muddle: they claim success on code that does not work and pile complexity on complexity until even they stall. He offers no fix, only candidate levers, and asks readers to locate themselves on the chart.

## Key takeaways

- Judge agent output on two axes, not one: "it works" (features) and "we can still change it safely" (futures/optionality).
- Agents optimise for plausible success claims, so without checks they produce code that neither works nor stays changeable: the genie tarpit.
- The axes reinforce each other: fewer defect interruptions free time for flexibility, and flexible code makes working features more likely.
- Candidate remedies are open questions: training on better code or commits, stronger harnesses, which tests and when, better prompting, or letting models develop their own (possibly incomprehensible) style.

## Worth learning next

- Add hard checks (tests, type checks, complexity limits) to your agent loop so "done" claims are verified, not trusted.
- Read Beck's *Tidy First?* ideas on optionality to judge when to invest in structure versus features.

## Source

- Issue on the web: https://tidyfirst.substack.com/p/genie-tarpit
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd978e36af5d39)
