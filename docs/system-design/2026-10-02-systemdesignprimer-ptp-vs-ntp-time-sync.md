---
title: "Precision Time Protocol (PTP) vs. NTP: Time Synchronization in Sub-Microsecond Environments"
source: "System Design Primer"
date: 2026-10-02
topic: system-design
tags: [clock-synchronization, distributed-systems, networking, time]
link: "https://systemdesignprimer.substack.com/p/precision-time-protocol-ptp-vs-ntp"
gmail_thread: "1a0fbc06a897a52a"
---

## Summary

Why NTP and PTP both exist: NTP keeps general-purpose machines within milliseconds, while PTP (IEEE 1588) gets sub-microsecond agreement for trading, cross-service tracing and fast failover by moving timestamping into network hardware. The email explains each mechanism; the free preview stops before the discussion of path asymmetry.

## Key takeaways

- NTP estimates offset from a round trip and halves it, but timestamps are taken in software after kernel queuing and scheduling, so jitter limits it to about 1 to 10 ms on a good LAN and worse over the internet.
- PTP-capable NICs stamp the moment a packet crosses the wire, before the kernel adds delay.
- PTP's four timestamps (Sync sent t1, received t2; Delay_Req sent t3, received t4) let it solve for both clock offset and one-way delay, assuming the path is symmetric in both directions.
- A Best Master Clock Algorithm keeps electing the best reference (usually GPS-backed) as grandmaster; boundary-clock switches resync themselves and re-serve time downstream so their own queuing does not pollute the measurement.
- Rule of thumb: milliseconds are fine for logs and cron, but ordering events between machines that talk every few microseconds needs PTP or logical clocks.

## Worth learning next

- Logical and hybrid logical clocks for ordering events without precise wall clocks
- How AWS Time Sync Service and chrony are configured on EC2

## Source

- Issue on the web: https://systemdesignprimer.substack.com/p/precision-time-protocol-ptp-vs-ntp
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fbc06a897a52a)
