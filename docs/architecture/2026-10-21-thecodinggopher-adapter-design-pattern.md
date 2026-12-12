---
title: "The Adapter Design Pattern"
source: "The Coding Gopher"
date: 2026-10-21
topic: architecture
tags: [design-patterns, abstraction, legacy-migration, strangler-fig, sdk-design]
link: "https://thecodinggopher.substack.com/p/the-adapter-design-pattern"
gmail_thread: "1a15ae7ed778bf72"
---

## Summary

An introduction to the Adapter (or Wrapper) pattern, a structural design pattern that lets code with incompatible interfaces work together, like a travel plug adapter. The example is an alerting system whose core code expects a `send(title, message)` interface, while a third-party Slack SDK offers `post_to_channel(channel_id, text)` with a different format. Instead of scattering type checks through business logic, a `SlackAdapter` implements the app's interface and translates both the call and the data format. The post closes with enterprise uses: isolating vendor SDKs, migrating legacy systems step by step, and translating data formats.

## Key takeaways

- The three roles: the target interface (what your app expects), the adaptee (the incompatible library you cannot change) and the adapter (implements the target and wraps the adaptee).
- Without an adapter, `if isinstance(...)` branches tie core logic to a vendor's method names and formats, so any SDK change ripples through the business code.
- The adapter translates both the method call and the data shape (for example, title and message into Slack markdown), and the core code just calls `send()` on every provider.
- Wrapping payment, SMS or cloud SDKs in your own adapters means switching vendors only requires a new adapter.
- Adapters help strangler-fig migrations by making a legacy store look like the new interface; they also handle format conversion such as XML to JSON.
- Use adapters as a defensive boundary: external code adapts to your interfaces, not the other way around.

## Links

- [The Adapter Design Pattern](https://thecodinggopher.substack.com/p/the-adapter-design-pattern) — The article itself, which has no outbound content links: it wraps a Slack SDK with a different method name and message format behind the app's own NotificationProvider interface, then lists vendor SDKs, legacy migration and XML-to-JSON translation as typical uses.

## Packages and tools

- [abc (Python standard library)](https://docs.python.org/3/library/abc.html) — Abstract base classes module; used to declare the NotificationProvider target interface · area: utilities
- [Python Slack SDK](https://github.com/slackapi/python-slack-sdk) — Official Slack client for Python; the article's adaptee is a simplified stand-in for a Slack SDK with a post-to-channel call · area: http-networking
- [Stripe](https://stripe.com/) — Payments API named as a vendor whose SDK objects should sit behind a payment adapter · area: utilities
- [Twilio](https://www.twilio.com/) — Messaging API named as a vendor to isolate behind an SMS adapter · area: utilities
- [AWS SDKs](https://aws.amazon.com/tools/) — AWS client libraries named as third-party objects that should not leak into core business logic · area: devops-infra

## Worth learning next

- Ports-and-adapters (hexagonal) architecture for Node.js services
- Wrapping AWS SDK and Kafka client calls behind your own interfaces for testability

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/the-adapter-design-pattern
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a15ae7ed778bf72)
