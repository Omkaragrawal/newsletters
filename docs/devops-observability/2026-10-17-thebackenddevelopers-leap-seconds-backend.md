---
title: "Leap Seconds: The Backend Time Zone You Never Knew You Had"
source: "The Backend Developers"
date: 2026-10-17
topic: devops-observability
tags: [time, ntp, distributed-systems, outages, reliability]
link: "https://thebackenddevelopers.substack.com/p/leap-seconds-the-backend-time-zone"
---

## Summary

Leap seconds are inserted irregularly (27 since 1972, the last at the end of 2016) to keep UTC within 0.9 s of Earth's rotation, and they have caused real outages, such as a roughly 40-minute Reddit outage and a Cloudflare DNS incident on 1 January 2017. The root problem is code that measures durations with the wall clock, which can step, repeat or go backwards. Leap seconds are being phased out by 2035 and none is scheduled for December 2026, but the replacement scheme is not defined yet. The practical defence lives in clock choice, storage format and NTP configuration rather than in application date libraries.

## Key takeaways

- Always measure elapsed time with a monotonic clock: `time.monotonic()` in Python, `System.nanoTime()` in Java, the monotonic reading inside Go's `time.Now()`, and `performance.now()` or `process.hrtime.bigint()` in Node.js.
- Store UTC or Unix timestamps and convert to local time only at the presentation boundary; keep time-zone logic out of business code.
- Leap smearing (spreading the extra second over 24 hours on the NTP side) keeps clocks continuous and invisible to apps; Google's public NTP smears, while other clouds historically did not, so configure chrony explicitly.
- Never mix smeared and non-smeared NTP sources in one fleet, or nodes will disagree by up to a second during the smear.
- Build tolerance for small clock skew (hundreds of ms) into token validation, cache TTLs and coordination logic.
- Most standard libraries cannot represent 23:59:60 (Python's datetime raises), so precise timescale work needs dedicated libraries such as Astropy.

## Worth learning next

- Wall clock vs monotonic clock in Node.js and how JWT `exp`/`nbf` checks handle clock skew
- chrony configuration and Amazon Time Sync Service on AWS
- Why distributed systems use logical or hybrid logical clocks instead of wall time for ordering
