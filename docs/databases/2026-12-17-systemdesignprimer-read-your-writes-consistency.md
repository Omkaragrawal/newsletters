---
title: "Read-Your-Writes Consistency: Why Your Post Vanishes When You Pull to Refresh"
source: "System Design Primer"
date: 2026-12-17
topic: databases
tags: [read-your-writes, replication-lag, consistency, mobile, idempotency]
link: "https://systemdesignprimer.substack.com/p/read-your-writes-consistency-why"
gmail_thread: "1a2824447764c88b"
---

## Summary

A user posts a comment, refreshes, and it's gone: the write hit the primary but the read hit a lagging replica. Read-your-writes is a promise about one user's view, so it's far cheaper than strong consistency. The lesson compares three patterns (primary window, write token, optimistic overlay), explains how phones break them, and what to watch on dashboards.

## Key takeaways

- Carry a write token: the primary returns its log position (Postgres LSN, MySQL GTID, or a version or hybrid timestamp), the client sends it on later reads, and a replica that hasn't applied it waits briefly or the read goes to a caught-up replica. No guessing, one comparison.
- The "read from primary for N seconds after a write" window is a bet that lag stays under N, and it fails during the incidents that push lag past it.
- Cap the token wait (tens to a few hundred ms) and rate-limit the fallback to the primary; otherwise a lag spike sends every recent writer to the primary at once and the fallback becomes the outage.
- On mobile, a token in app memory dies on force-quit and a token on the device doesn't reach the user's other device; for cross-device guarantees store it server-side per user (one cache lookup per read).
- Optimistic overlays flicker when a stale refresh removes the pending item; keep it on screen until a server read confirms its ID, with a timeout. Strong apps combine overlay and token.
- Retries on weak networks can duplicate writes and lose the token; send an idempotency key so a retry returns the original log position.
- Watch p99 replica lag (not the average), the fallback rate (healthy is a few percent or less), the wait-time histogram and the client's count of overlay items never confirmed.

## Links

- [Read-Your-Writes Consistency: Why Your Post Vanishes When You Pull to Refresh](https://systemdesignprimer.substack.com/p/read-your-writes-consistency-why) — The lesson itself, with no outbound content links: three read-your-writes patterns, mobile failure modes, dashboard signals and the open question of tokens after a failover (to be covered with TLA+ in a paid lesson).

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Its WAL position (LSN) works as the write token. · area: databases-orms
- [MySQL](https://www.mysql.com/) — Its GTID works as the write token. · area: databases-orms
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html) — Formal specification language and model checker suggested for verifying the rule across crashes and failovers. · area: testing

## Worth learning next

- Implement LSN-based read-your-writes in a Node.js API on Postgres replicas (`pg_current_wal_lsn()` on write, `pg_last_wal_replay_lsn()` on the replica).
- What happens to a client's token when a replica with a shorter log is promoted after failover.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/read-your-writes-consistency-why
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2824447764c88b)
