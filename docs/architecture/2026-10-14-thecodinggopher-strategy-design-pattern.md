---
title: "Mastering the Strategy Design Pattern"
source: "The Coding Gopher"
date: 2026-10-14
topic: architecture
tags: [design-patterns, refactoring, abstraction, payments]
link: "https://thecodinggopher.substack.com/p/mastering-the-strategy-design-pattern"
gmail_thread: "1a136db7a0844d35"
---

## Summary

The issue explains the Strategy pattern as a cure for the "God method", a single function full of if/elif branches for every variant of a business rule. Using an e-commerce checkout that keeps gaining payment methods (card, PayPal, crypto), it shows how each new branch forces edits to core code and breaks the Open/Closed Principle. The fix is a strategy interface, one concrete class per payment method, and a context object (the cart) that holds a strategy and delegates to it, so behaviour can be swapped at runtime. It closes with common uses such as routing algorithms, data exporters and pluggable authentication.

## Key takeaways

- A growing conditional that switches on a "type" string is a sign the behaviour should be extracted into separate strategies.
- The pattern has three parts: a strategy interface, concrete strategies, and a context that delegates to whichever strategy it holds.
- New behaviour is added by writing a new class, not by editing the context, which follows the Open/Closed Principle.
- Composition replaces inheritance and branching, and each strategy can be unit tested or mocked on its own.
- Typical fits: payment providers, export formats (CSV, PDF, JSON), route calculation, and authentication methods (SAML, OAuth2, local).

## Links

- [Mastering the Strategy Design Pattern](https://thecodinggopher.substack.com/p/mastering-the-strategy-design-pattern) — The article itself, which has no outbound content links: it refactors a Python checkout method full of payment branches into a PaymentStrategy interface, one class per payment method and a cart that delegates to whichever strategy is set at runtime.

## Packages and tools

- [abc (Python standard library)](https://docs.python.org/3/library/abc.html) — Abstract base classes module; the example uses ABC and @abstractmethod to define the PaymentStrategy interface · area: utilities

## Worth learning next

- Implement payment or notification providers in a Node.js/TypeScript service as strategies behind an interface, chosen from a registry map instead of a switch.
- Compare Strategy with the Factory and Adapter patterns, which often appear together when integrating third-party APIs.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/mastering-the-strategy-design-pattern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a136db7a0844d35)
