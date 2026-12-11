---
title: "Security Breaks in the Gaps Between Your Reviews"
source: "Daily Dose of Data Science"
date: 2026-11-17
topic: security
tags: [idor, access-control, microservices, code-review, ai-agents]
link: "https://blog.dailydoseofds.com/p/security-breaks-in-the-gaps-between"
---

## Summary

The issue opens with a summary of the architecture for always-on agents (event inbox, timers, memory, permissions, outbox), then runs a sponsored test of cross-service access-control bugs. Two FastAPI services were built with a coding agent: a gateway that authenticates and forwards a user id header, and an orders service that trusted it. Removing the ownership check created an IDOR, and the piece walks through catching it in existing code, at PR time, in a refactor, and after a push that skipped review.

## Key takeaways

- The riskiest access-control bugs live between services: the gateway authenticates, but the downstream service must still check resource ownership.
- Pattern echoes the Next.js middleware bypass (CVE-2025-29927): an internal header (x-middleware-subrequest) was trusted without checking where it came from.
- Gateways forwarding identity in headers must strip any client-supplied copy and overwrite it with the authenticated id.
- Put ownership checks inside the database query, and return the same 404 for "not yours" and "does not exist" so attackers cannot enumerate ids.
- Make a security check a required status check in branch protection; a failing check alone does not block merges.
- Always-on agents: route webhooks, timers and messages through a durable deduplicated inbox with one worker, keep memory in durable storage, inject credentials through a proxy, and use deferred tool calls for human approval.

## Worth learning next

- Authorization patterns in Node.js microservices (policy checks per resource, not per route).
- OWASP API Security Top 10, especially BOLA/IDOR.
- Durable inbox/outbox patterns for event-driven workers (ties to Kafka consumers).
