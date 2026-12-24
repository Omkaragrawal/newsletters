---
title: "I struggled with mobile system design until I learned these 53 concepts"
source: "System Design One"
date: 2026-05-07
topic: system-design
tags: [mobile, offline-first, eventual-consistency, crdt, retries, sync]
link: "https://newsletter.systemdesign.one/p/mobile-system-design-concepts"
gmail_thread: "19e01bfea422919f"
---

## Summary

Part 2 of a three-part series by guest author Shefali Jangid, covering 20 more mobile system design concepts in data sync, security, and app lifecycle and performance. Each concept gets how it works, a real example, trade-offs and why it matters on phones. Free preview: the email covers the data sync group (conflict resolution, delta sync, eventual consistency, background sync and retry queues, optimistic UI); the security and performance sections are behind the paywall.

## Key takeaways

- Conflict resolution options: last-write-wins (simple, loses earlier edits; Dropbox falls back to a "conflicted copy"), versioning (merge or ask the user), and CRDTs (automatic merges, used by Figma and Notion, but complex and not for every data type).
- Delta sync: after a full first sync, the client sends a server-issued sync token (Google Contacts' syncToken, CloudKit's serverChangeToken) and gets only changes; the server must keep a change log and tombstones for deletes.
- Order updates by server-generated timestamps or sequence numbers, never client clocks, which drift.
- Retry queues persist failed actions locally and replay them on reconnect (WorkManager on Android, BGTaskScheduler on iOS), but background windows are short and unpredictable, so also sync when the app opens.
- Optimistic UI updates the screen before the server confirms and rolls back on failure; avoid it for irreversible actions such as payments or permanent deletes.

## Links

- [The 53 Concepts for Highly Effective Mobile System Design (part 1)](../system-design/2026-03-25-systemdesignone-53-concepts-mobile-system-design.md) — Part 1 of the series on this site: networking, caching, offline and storage.
- [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager) — Android's API for deferrable, guaranteed background work under OS battery limits (not read: fetch limit).
- [BGTaskScheduler](https://developer.apple.com/documentation/backgroundtasks/bgtaskscheduler) — iOS scheduler for background refresh and processing tasks (not read: fetch limit).

## Packages and tools

- [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager) — Android background task scheduling with constraints and retries · area: utilities
- [BGTaskScheduler](https://developer.apple.com/documentation/backgroundtasks/bgtaskscheduler) — iOS background task scheduling · area: utilities
- [Auth0 for AI Agents](https://auth0.com/) — Sponsor: agent auth with asynchronous (CIBA) human approval for critical actions · area: security

## Worth learning next

- Designing a backend sync API with change tokens, tombstones and idempotent replays.
- CRDT basics (counters, sets, sequence CRDTs) and libraries such as Yjs or Automerge.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/mobile-system-design-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e01bfea422919f)
