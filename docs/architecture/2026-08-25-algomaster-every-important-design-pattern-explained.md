---
title: "Every Important Design Pattern Explained in 18 Minutes"
source: "AlgoMaster Newsletter"
date: 2026-08-25
topic: architecture
tags: [design-patterns, low-level-design, oop, gang-of-four, coding-interviews]
link: "https://blog.algomaster.io/p/every-important-design-pattern-explained"
gmail_thread: "1a0371b083e402c1"
---

## Summary

A one-article tour of the 15 Gang of Four patterns that come up most in interviews and day-to-day code, with short Java examples and a companion 18-minute video. It covers three creational patterns (Singleton, Builder, Factory Method), five structural ones (Adapter, Facade, Proxy, Decorator, Composite) and seven behavioural ones (Strategy, Observer, State, Command, Template Method, Iterator, Chain of Responsibility). Each section starts from a concrete problem (a notification system, a payment gateway, a video publishing flow, a file tree, a request pipeline) and ends with a hand-off to the next pattern. It closes with a one-line "use it when" table for picking a pattern by the problem rather than by memorising class diagrams.

## Key takeaways

- Pick a pattern by the problem it solves, not by its class diagram: one shared instance (Singleton), many optional fields (Builder), subclasses choose the concrete type (Factory Method), mismatched interfaces (Adapter), a complex subsystem (Facade), controlled or lazy access (Proxy), added behaviour without subclassing (Decorator), part-whole trees (Composite).
- Singleton hides dependencies and hurts testing; creating the object once and passing it through constructors usually gives the same "one instance" without global access. In Java an enum is the simplest safe Singleton.
- Builder fixes telescoping constructors: required fields go in the builder's constructor, optional ones through named chainable setters, and `build()` returns the finished object.
- Adapter translates both names and units (the example converts cents to dollars) so the checkout code keeps calling one `PaymentProcessor` interface for every provider.
- Decorator avoids a subclass explosion: small wrappers that each add one behaviour (bold, italic, underline) can be stacked in any order because they share the wrapped interface.
- Chain of Responsibility suits request pipelines (authentication, authorisation, rate limit, validation): each handler either stops the request or passes it on, and different endpoints can wire different chains without touching handler code, which is how Express/Koa middleware works in Node.js.
- Behavioural cheat sheet: interchangeable algorithms (Strategy), many listeners for one event (Observer), behaviour that depends on current state (State), actions to queue, log, retry or undo (Command), a shared workflow with a few varying steps (Template Method), traversal without exposing storage (Iterator).

## Links

- [Design patterns resource hub](https://algomaster.io/learn/lld/design-patterns) — Introduces design patterns as reusable answers to recurring design problems, traces them to the 1994 Gang of Four book, groups them into creational, structural and behavioural, and notes the over-engineering criticism.
- [Video: design patterns in 18 minutes](https://www.youtube.com/watch?v=rpt8PpIPhJQ) — The companion video with animations and code for all 15 patterns. (not read: failed)

### Creational

- [Singleton](https://algomaster.io/learn/lld/singleton) — Covers lazy, thread-safe, double-checked, eager, Bill Pugh holder, enum and static-block variants with a cache manager example, and warns about race conditions, hidden global state that complicates tests, and mixing responsibilities.
- [Builder](https://algomaster.io/learn/lld/builder) — Builds complex objects step by step in six languages; recommended when many optional fields make telescoping constructors and null-filled argument lists error-prone, with an optional Director for reusable configurations.
- [Factory Method](https://algomaster.io/learn/lld/factory-method) — A creator base class owns the workflow and subclasses pick the product; useful when the type is known only at runtime, and it contrasts this with a Simple Factory whose switch must be edited for every new type.

### Structural

- [Adapter](https://algomaster.io/learn/lld/adapter) — Wraps a legacy or third-party class in a translator that implements the interface the client expects; prefers the composition-based object adapter, since class adapters need multiple inheritance.
- [Facade](https://algomaster.io/learn/lld/facade) — One simplified entry point (a deployment facade in its example) that coordinates many subsystems in order, reducing coupling while still letting callers use subsystems directly.
- [Proxy](https://algomaster.io/learn/lld/proxy) — A stand-in with the same interface that controls access to the real object; the issue's example delays loading a high-resolution image until `display()` is called. (not read: fetch limit)
- [Decorator](https://algomaster.io/learn/lld/decorator) — Adds behaviour by wrapping an object that shares its interface; the issue stacks bold, italic and underline decorators on a plain text view. (not read: fetch limit)
- [Composite](https://algomaster.io/learn/lld/composite) — Lets files and folders share one interface so size and print operations recurse without type checks. (not read: fetch limit)

### Behavioural

- [Strategy](https://algomaster.io/learn/lld/strategy) — Puts each interchangeable algorithm (shipping cost, payment) in its own class behind one interface so a context can swap them at runtime, replacing tangled if-else branches; use an abstract class when strategies share code.
- [Observer](https://algomaster.io/learn/lld/observer) — Several subscribers react to one subject's events without the subject knowing their concrete types. (not read: fetch limit)
- [State](https://algomaster.io/learn/lld/state) — Moves state-dependent behaviour into one class per state so transitions replace large conditionals. (not read: fetch limit)
- [Command](https://algomaster.io/learn/lld/command) — Wraps an action as an object so it can be queued, logged, retried or undone. (not read: fetch limit)
- [Template Method](https://algomaster.io/learn/lld/template-method) — A base class fixes the workflow and lets subclasses fill in a few steps. (not read: fetch limit)
- [Iterator](https://algomaster.io/learn/lld/iterator) — Traverses a collection without exposing how it stores its elements. (not read: fetch limit)
- [Chain of Responsibility](https://algomaster.io/learn/lld/chain-of-responsibility) — Passes a request through a configurable series of handlers, each of which may stop it; the issue builds auth, rate-limit and validation chains per endpoint. (not read: fetch limit)

## Worth learning next

- Map each pattern to Node.js idioms: middleware chains (Chain of Responsibility), EventEmitter (Observer), streams and async iterators (Iterator), dependency injection instead of Singletons.
- Use State and Command for payment or order workflows with retries and audit logs.
- When patterns over-engineer: prefer plain functions and composition in TypeScript before class hierarchies.

## Source

- Issue on the web: https://blog.algomaster.io/p/every-important-design-pattern-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0371b083e402c1)
