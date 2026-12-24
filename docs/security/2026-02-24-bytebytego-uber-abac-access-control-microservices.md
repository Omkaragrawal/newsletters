---
title: "How Uber Reinvented Access Control for Microservices"
source: "ByteByteGo"
date: 2026-02-24
topic: security
tags: [authorization, access-control, abac, microservices, case-study]
link: "https://blog.bytebytego.com/p/how-uber-reinvented-access-control"
gmail_thread: "19c9080315c5cc78"
---

## Summary

A walkthrough of Charter, Uber's central authorization policy service, and its move to attribute-based access control (ABAC). Every request is framed as "can an Actor do an Action on a Resource in a Context?", with actors named in SPIFFE format and resources as UON URIs. Policies live in Charter and are pushed to services, where a local library (authfx) evaluates them in microseconds. ABAC adds an optional condition written in Google's Common Expression Language (CEL), evaluated against attributes fetched at request time from pluggable attribute stores.

## Key takeaways

- Basic actor-action-resource policies can't express "rep's region must match the customer's region", "self or manager" or "member of all these groups"; a boolean condition over attributes can.
- Keep evaluation local: policies are distributed to each service and checked in-process, so decisions stay in microseconds even with conditions.
- Four attribute store interfaces (actor, resource, action, environment), each declaring `SupportedAttributes()`, let the engine pre-compile expressions, validate that every needed attribute exists, and fetch lazily only what an expression uses.
- CEL was chosen over a home-grown language: familiar syntax, typed values, macros like `actor.groups.exists(g, g == 'admin')`, Go and Java implementations, and microsecond evaluation.
- One wildcard policy replaced thousands of per-topic Kafka policies: allow admin on `uon://topics.kafka/production/*` if the actor's AD groups intersect the topic's "Develop" owners from the uOwn ownership service, so access follows ownership changes with no policy edits.
- About 70 Uber services adopted ABAC; the big win is separating policy from code so owners change access rules without deploying.

## Links

- [Attribute-Based Access Control at Uber](https://www.uber.com/blog/attribute-based-access-control-at-uber) — Uber Engineering's original post on adding ABAC conditions and attribute stores to Charter. (not read: fetch limit)
- [Attribute-based access control](https://en.wikipedia.org/wiki/Attribute-based_access_control) — Background on the ABAC model and its terms (PIP, PDP, policies over attributes). (not read: fetch limit)
- [Common Expression Language (CEL)](https://github.com/google/cel-spec) — Specification of Google's small, fast, non-Turing-complete expression language used for the conditions. (not read: fetch limit)

## Packages and tools

- [CEL](https://github.com/google/cel-spec) — Expression language for policy conditions with Go and Java runtimes. · area: security
- [SPIFFE](https://spiffe.io/) — Standard for workload and identity naming used for actors. · area: security
- [Apache Kafka](https://kafka.apache.org/) — Event streaming platform whose topic admin access is governed by one ABAC policy. · area: messaging-queues

## Worth learning next

- Policy engines for Node.js services (CEL bindings, OPA/Rego, Cedar) and when to evaluate locally vs. call a central PDP.
- Modelling ownership data (like uOwn) so authorization can derive from it instead of hand-kept ACLs.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-uber-reinvented-access-control
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c9080315c5cc78)
