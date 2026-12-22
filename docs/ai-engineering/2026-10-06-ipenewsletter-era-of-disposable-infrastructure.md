---
title: "Welcome To The Era of Disposable Infrastructure."
source: "Last Week in Plain English"
date: 2026-10-06
topic: ai-engineering
tags: [agent-infrastructure, sandboxes, durable-execution, sqlite, serverless]
link: "https://ipenewsletter.substack.com/p/welcome-to-the-era-of-disposable-infrastructure"
gmail_thread: "1a110900f40cae10"
---

## Summary

A weekly developer roundup arguing that AI agents are pushing infrastructure towards environments that are cheap to create, cheap to discard and hard to lose to failure. It ties together OpenAI's always-on "Dots" agents, Supabase acquiring Turso, Cloudflare's rebuilt Containers and Pi Durable, then audits what five AI models recommend for per-task sandboxes and closes with short news items. A sponsor slot opens the email and the audit was run with the sponsor's tool; article links are redirect-only, so none are listed.

## Key takeaways

- The pattern: create execution environments on demand, throw them away afterwards, and put durability into state, identity and recovery. Cloudflare makes the compute disposable; Pi Durable makes the work durable.
- An always-on agent is closer to a tenant than a request (own filesystem, compute and a job that outlives the chat), so persistent per-agent machines are a bad fit for a million workloads that run an hour and idle for six.
- Supabase says over a million databases are created on it each week, about 70% by agents or AI tools; buying Turso (a Rust rewrite of SQLite) gives agents throwaway file-like databases, with the plan to "graduate" them to Postgres when a project matters.
- Cloudflare Containers now let code choose image and instance type per sandbox at runtime; median start dropped from over 4 s to 648 ms in a ComputeSDK benchmark, and a Durable Object keeps state while the filesystem sleeps.
- A filesystem snapshot preserves the workspace, not which steps are done. Pi Durable checkpoints each model and tool call so another process can resume a crashed run, and separates steps safe to replay from ones that must not run twice (checkpoints plus idempotency, brought into the agent runtime).
- Audit result: all five models picked E2B first (Firecracker microVM per sandbox, Apache-2.0, self-hostable), and most also suggested Daytona even though its repo was archived on 3 October 2026, a stale-data trap. Sound shared advice: microVMs over plain containers, default-deny egress, hard TTLs, short-lived credentials, and extract results before teardown.
- News: Sindre Sorhus disabled external pull requests on his repos because of AI-generated PR spam; turbopuffer v3 makes vector search a secondary index; TC39 advanced iterator helpers, `JSON.parse` options, `export defer`, BigInt exponentiation and dynamic code brand checks.

## Packages and tools

- [Turso](https://github.com/tursodatabase/turso) — Rust rewrite of SQLite aimed at very large numbers of small databases · area: databases-orms
- [E2B](https://github.com/e2b-dev/E2B) — Open-source sandboxes for running AI-generated code in Firecracker microVMs · area: devops-infra
- [Firecracker](https://github.com/firecracker-microvm/firecracker) — Lightweight microVM monitor that gives each sandbox its own kernel · area: devops-infra
- [Cloudflare Containers](https://developers.cloudflare.com/containers/) — On-demand containers controlled from Workers, now with runtime-chosen images and sizes · area: devops-infra
- [Supabase](https://supabase.com/) — Postgres platform acquiring Turso and launching hosted agent sandboxes · area: databases-orms

## Worth learning next

- Durable execution engines (Temporal, Inngest) and how they checkpoint steps
- Isolation levels for untrusted code: containers vs gVisor vs microVMs

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/welcome-to-the-era-of-disposable-infrastructure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a110900f40cae10)
