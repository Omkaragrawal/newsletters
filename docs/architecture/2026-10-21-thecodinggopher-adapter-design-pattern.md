---
title: "The Adapter Design Pattern"
source: "The Coding Gopher"
date: 2026-10-21
topic: architecture
tags: [design-patterns, abstraction, legacy-migration, strangler-fig, sdk-design]
link: "https://thecodinggopher.substack.com/p/the-adapter-design-pattern"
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

## Worth learning next

- Ports-and-adapters (hexagonal) architecture for Node.js services
- Wrapping AWS SDK and Kafka client calls behind your own interfaces for testability
