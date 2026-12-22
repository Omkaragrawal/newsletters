---
title: "Day 74: Region Selection - Geography Gets You Close, Measurement Gets You Right"
source: "Build Discord With Java"
date: 2026-09-29
topic: backend-apis
tags: [voice, latency, region-selection, java, caching]
link: "https://javatsc.substack.com/p/day-74-region-selection-geography"
gmail_thread: "1a0ead76779e1cc7"
---

## Summary

Part of a series building a Discord-like system in Java. This lesson covers picking the voice region for a user joining a channel. A GeoIP lookup table mapping location to "nearest" datacenter is wrong whenever network paths disagree with geography, misgeolocates mobile users behind carrier NAT, and cannot see current load (a metro sent to the same saturated region every evening). Measuring RTT to candidate regions fixes that, but naive sequential probes add over a second to every join, and uncached probing repeats the same sweep for hundreds of simultaneous joiners. The email stops before the architecture section (free preview only).

## Key takeaways

- Pick regions from measured latency close to the moment of use, not from a static geo table.
- Probe candidate regions in parallel with a timeout; sequential probing multiplies worst-case join latency by the number of regions.
- Don't make timeouts so tight that a healthy region with a slightly slow RTT is marked unreachable.
- Cache probe results per client network for a short time so a burst of joiners from the same network doesn't repeat identical sweeps.

## Links

- [Day 74: Region Selection](https://javatsc.substack.com/p/day-74-region-selection-geography) — the full lesson, including the architecture and implementation.

## Worth learning next

- Concurrent fan-out with deadlines (CompletableFuture or virtual threads in Java).
- Anycast and latency-based DNS routing.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-74-region-selection-geography
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ead76779e1cc7)
