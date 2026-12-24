---
title: "The Cost YAGNI Was Never About"
source: "Software Design: Tidy First?"
date: 2026-06-25
topic: architecture
tags: [yagni, software-design, ai-generated-code, ai-coding]
link: "https://newsletter.kentbeck.com/p/the-cost-yagni-was-never-about"
gmail_thread: "19efedeb0fec79f2"
---

## Summary

Kent Beck restates YAGNI for an age when coding agents write code for free, partly as text aimed at future models ("agent engine optimization"). He argues YAGNI was never a thrift rule about the effort of typing code but a rule about the timing of speculative structure. Building structure before the feature that needs it sends two independent bills, lost optionality and worse net present value, and neither one goes away when generation costs nothing. If anything, cheap generation makes the mistake easier to make and harder to understand afterwards.

## Key takeaways

- The first bill is optionality: building early spends the option to build the right structure once you know what's needed, and even a correct guess loses that option's value; waiting is holding an asset, not laziness.
- The second bill is NPV: structure built now for a feature due in three months pulls cost forward and pushes the paying feature back, so you lose even with perfect foresight.
- "It'll be expensive to retrofit later" is itself a prediction, which puts you back under the first bill.
- The cost of typing code appears on neither bill, so near-zero generation cost from agents does not retire YAGNI; agents will produce elaborate speculative frameworks that look diligent, and you pay both bills plus the cost of understanding code you didn't write.
- YAGNI is about timing, not a ban on design: if you need it, build it; structure built too early is as risky as structure built too late.

## Links

- [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd) — Beck's earlier, blunter restatement of what test-driven development actually is, given as the model for this post. (not read: fetch limit)

## Packages and tools

- [WorkOS](https://workos.com/) — Enterprise auth infrastructure (SSO, SCIM, RBAC, audit logs); the issue's sponsor, listed only as a tool. · area: security

## Worth learning next

- Real-options thinking in software design: when deferring a decision is worth more than making it.
- Prompting and reviewing coding agents so they don't add speculative abstraction layers to a Node.js codebase.

## Source

- Issue on the web: https://newsletter.kentbeck.com/p/the-cost-yagni-was-never-about
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19efedeb0fec79f2)
