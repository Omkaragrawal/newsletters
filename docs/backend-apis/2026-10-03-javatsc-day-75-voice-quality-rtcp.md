---
title: "Day 75: Voice Quality Metrics - What RTCP Actually Tells You"
source: "Build Discord With Java"
date: 2026-10-03
topic: backend-apis
tags: [webrtc, rtp, observability, concurrency, java]
link: "https://javatsc.substack.com/p/day-75-voice-quality-metrics-what"
gmail_thread: "1a0ff7078743d209"
---

## Summary

Day 75 of the build-Discord-in-Java course measures voice call quality the way RFC 3550 defines it: packet loss from extended RTP sequence numbers, jitter as smoothed variance in transit time, and RTCP Receiver Reports encoded byte for byte. It explains why naive counters and arrival-gap averages mislead, picks a concurrency strategy per tracker, and ships a runnable project with a dashboard, tests and a load generator.

## Key takeaways

- A counter that only goes up shows throughput, not quality; you need expected vs received packets, which means unwrapping 16-bit RTP sequence numbers that roll over at 65,536.
- RFC 3550 jitter is not the gap between arrivals: it is `J += (|D| - J) / 16`, where D is the change in transit time (arrival minus the packet's RTP timestamp). A regular stream running 40 ms late has zero jitter.
- Report fraction lost per interval as well as cumulative loss; cumulative loss never recovers after a bad patch, interval loss shows whether the call is bad right now and is the number worth paging on.
- `if (seq > highest) highest = seq` loses updates when several threads handle one SSRC; the course uses a CAS retry loop on a VarHandle for the single-value tracker and `synchronized` for the two-field jitter state that must update together.
- Run reporting on its own scheduler so "since last report" bookkeeping is never concurrent with itself; real RTCP randomises report timing by about 5% so large sessions do not report in bursts.
- Alert separately when RTCP reports stop arriving for a source still sending RTP: that is a broken reporting path, not a quiet call. Test lock-free code under real concurrent load, not only single-threaded unit tests.

## Links

- [Day 75 code on GitHub](https://github.com/sysdr/discord-flux-p/tree/main/day75) — Lesson project with the RTP reactor, RTCP collector, report scheduler, dashboard, JUnit suite and load generator. (not read: from issue text)

## Worth learning next

- Compare-and-swap patterns vs locks, and `Atomics` on SharedArrayBuffer in Node.js worker threads
- Interval vs cumulative metrics when designing Prometheus counters and gauges

## Source

- Issue on the web: https://javatsc.substack.com/p/day-75-voice-quality-metrics-what
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ff7078743d209)
