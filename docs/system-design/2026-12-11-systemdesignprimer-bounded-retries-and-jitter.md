---
title: "Bounded Retries and Jitter"
source: "System Design Primer"
date: 2026-12-11
topic: system-design
tags: [retries, backoff, jitter, thundering-herd, resilience]
link: "https://systemdesignprimer.substack.com/p/bounded-retries-and-jitte"
gmail_thread: "1a2655b17b26f363"
---

## Summary

A short "scan" issue (the full deep dive is still to come) on why retries can turn a three-second restart into a four-minute outage. When every client that lost its connection retries on the same fixed timer, each recovery attempt meets a wall of synchronised traffic and the server never gets room to warm up. The fix is backoff plus jitter plus two hard caps.

## Key takeaways

- Backoff without jitter doesn't spread retries out: clients that failed together retry together, so the spike just moves to 1 s, 2 s, 4 s as synchronised waves.
- Backoff grows the wait after each failure (1 s, 2 s, 4 s). Jitter makes each client pick a random moment between zero and the current limit, which breaks the synchronisation.
- "Bounded" means two caps: a maximum wait and a maximum number of attempts. After the last attempt the client fails loudly instead of retrying forever.
- Audit question worth asking of every client config: is the retry delay randomised, or a fixed number?

## Links

- [Bounded Retries and Jitter](https://systemdesignprimer.substack.com/p/bounded-retries-and-jitte) — The post itself, a short scan with no outbound links or named tools. It explains how synchronised retries keep a restarting service down and why backoff needs jitter plus caps on wait and attempts; the full deep dive comes later.

## Worth learning next

- Implement full-jitter backoff (`uniform(0, min(cap, base*2^n))`) with an attempt cap in a Node.js HTTP client and compare load graphs with and without jitter.
- Retry budgets and having exactly one layer own retries, so a restart doesn't get amplified by every tier.

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/bounded-retries-and-jitte
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2655b17b26f363)
