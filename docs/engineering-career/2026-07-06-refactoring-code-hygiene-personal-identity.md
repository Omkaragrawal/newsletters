---
title: "Code hygiene, personal identity, and weekly readings!"
source: "Refactoring"
date: 2026-07-06
topic: engineering-career
tags: [code-quality, coding-agents, quality-gates, career-growth, abstractions]
link: "https://refactoring.fm/p/code-hygiene-personal-identity-and"
gmail_thread: "19f36427af8a47e1"
---

## Summary

A Monday Ideas edition with two short essays and three readings. First, AI makes code hygiene enforceable for the first time: agents can be given rules (write tests, keep files small, refactor before adding behaviour) and automated gates make those rules non-negotiable. Second, much AI anxiety is about professional identity, and defining yourself broadly (by the problems you care about rather than a narrow skill) makes you more adaptable. The readings cover Kent Beck on what YAGNI's cost really is, Sandi Metz on the wrong abstraction, and Bruce Schneier on liability for AI agents.

## Key takeaways

- Pair guidance with gates: rules in agent instructions set the floor, and coverage checks, code-health thresholds, linters and static analysis enforce it; run the gates early so feedback arrives while fixes are still cheap.
- AI can raise code quality rather than lower it, because hygiene that used to depend on someone caring enough to push for it can now be applied automatically at almost no extra cost.
- YAGNI was never about the cost of typing code: building ahead spends optionality early and pulls investment forward before the feature can pay back, which still holds when AI makes code cheap.
- Duplication is usually cheaper than the wrong abstraction; once an abstraction starts collecting parameters and conditionals, going back to duplication is often the fastest way forward.
- Reframe your role around why you do the work and which problems you want to solve (for example "helping people grow" rather than "Director of Engineering") so tool shifts feel like openings, not threats.

## Links

### Weekly readings

- [The Cost YAGNI Was Never About (Kent Beck)](https://newsletter.kentbeck.com/p/the-cost-yagni-was-never-about) — Reframes YAGNI for the AI era: the real cost is spending optionality and investment before a feature can repay it, not writing the code. (not read: fetch limit)
- [The Wrong Abstraction (Sandi Metz)](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction) — Prefer duplication over the wrong abstraction; when an abstraction accumulates flags and special cases, inline it back and re-extract. (not read: fetch limit)
- [AI and Liability (Bruce Schneier)](https://www.schneier.com/blog/archives/2026/06/ai-and-liability.html) — Companies should be as liable for what their AI agents say and do as for their employees or published content; "the model said so" is no excuse. (not read: fetch limit)

## Worth learning next

- Add a code-health gate (coverage threshold, complexity limit, lint rules) to CI for a Node.js repo and give your coding agent matching written rules.
- Re-read Sandi Metz's essay and audit one shared helper in your codebase that has grown flags and conditionals.

## Source

- Issue on the web: https://refactoring.fm/p/code-hygiene-personal-identity-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f36427af8a47e1)
