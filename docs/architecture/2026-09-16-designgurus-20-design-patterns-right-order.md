---
title: "20 Design Patterns Every Software Engineer Should Learn, in the Right Order"
source: "System Design Nuggets"
date: 2026-09-16
topic: architecture
tags: [design-patterns, object-oriented-design, overengineering, career-growth]
link: "https://designgurus.substack.com/p/the-right-order-to-learn-design-patterns"
gmail_thread: "1a0aaff2f0d70d2c"
---

## Summary

Reading all Gang of Four patterns at once buries the useful ones and leads to pattern overuse (a factory for one type, a strategy for a simple if-else). The guide groups twenty patterns by career stage: seven core patterns for juniors, six intermediate ones for mid-level engineers and advanced patterns for seniors, each with the problem it solves, what it looks like and when it is overkill. The emailed part covers the core seven and the start of the intermediate set.

## Key takeaways

- Reach for a pattern only when a specific recurring problem makes it the simplest solution; patterns are answers to problems, not vocabulary to show off.
- Builder pays off at four or more construction parameters with optional ones (telescoping constructors); for two or three required parameters a plain constructor is clearer.
- Factory Method centralises runtime type selection (email, push, SMS notifications) so adding a type touches one place; Strategy replaces a growing algorithm-selecting conditional with polymorphism, but a single small conditional is often more readable.
- Adapter is for integrating code you do not control (third-party or legacy APIs), not for code you own; Decorator avoids subclass explosion when behaviour is added selectively at runtime; Facade simplifies one subsystem and must not become a god class.
- Chain of Responsibility is what Express middleware implements (auth, rate limiting, logging, validation each passing to the next); State replaces large state-based conditionals with one class per state.

## Links

- [20 Design Patterns Every Software Engineer Should Learn, in the Right Order](https://designgurus.substack.com/p/the-right-order-to-learn-design-patterns) — The full roadmap including the remaining intermediate patterns and the advanced set for seniors. (not read: from issue text)

## Packages and tools

- [express](https://www.npmjs.com/package/express) — Node.js web framework whose middleware chain is the canonical Chain of Responsibility example. · area: web-frameworks

## Worth learning next

- Writing Express or Fastify middleware and hooks as a chain of small handlers
- State machines for order or payment workflows (XState or a transitions table)
- Adapter layers around third-party payment and notification SDKs

## Source

- Issue on the web: https://designgurus.substack.com/p/the-right-order-to-learn-design-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0aaff2f0d70d2c)
