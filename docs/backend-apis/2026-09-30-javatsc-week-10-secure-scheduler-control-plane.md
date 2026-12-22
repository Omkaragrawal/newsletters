---
title: "Week 10: Management, Security & Testing (Days 46–50)"
source: "Hands-on System Design with Java Spring Boot"
date: 2026-09-30
topic: backend-apis
tags: [job-scheduler, leader-election, idempotency, rbac, spring-boot]
link: "https://javatsc.substack.com/p/week-10-management-security-and-testing"
gmail_thread: "1a0f0272fff5420a"
---

## Summary

A course week that builds a control plane for a distributed job scheduler in Spring Boot: a persisted task registry, ad-hoc triggers, searchable execution history, a web console, role-based access, database leases for leader election and non-overlapping runs, integration tests and bounded chaos controls. The email covers the management/execution split, roles and lease-based coordination before cutting off (free preview only).

## Key takeaways

- Separate the management plane (create, pause, edit, trigger) from the execution plane that turns stored definitions into runs; they scale very differently.
- The database is the source of truth: an "accepted" API response should mean a durable execution record exists, not that the work finished.
- Use renewable leases with expiry instead of a `leader=true` flag; a lease cannot survive a network split forever. Choose a duration longer than normal DB pauses but shorter than your recovery objective.
- Give scheduled runs deterministic idempotency keys and let API callers send an `Idempotency-Key`; a unique constraint makes retries return the existing execution.
- Use narrow roles (viewer, operator who can trigger, admin who can change definitions) and audit every mutation; in production use TLS and OIDC rather than Basic auth.

## Links

- [Week 10: Management, Security & Testing](https://javatsc.substack.com/p/week-10-management-security-and-testing) — the full lesson with tests and chaos controls.

## Worth learning next

- `SELECT ... FOR UPDATE SKIP LOCKED` for DB-backed job claiming.
- Fencing tokens to protect against stale lease holders.

## Source

- Issue on the web: https://javatsc.substack.com/p/week-10-management-security-and-testing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f0272fff5420a)
