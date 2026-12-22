---
title: "System Design of Top K Elements"
source: "Better Engineering"
date: 2026-10-02
topic: system-design
tags: [top-k, count-min-sketch, stream-processing, system-design-interview]
link: "https://betterengineers.substack.com/p/system-design-of-top-k-elements"
gmail_thread: "1a0fa265c4cd328f"
---

## Summary

A system design interview walkthrough of the Top K / heavy hitters problem behind trending hashtags, bestseller lists and app store charts. The email covers the problem framing and requirements; the design itself (Count-Min Sketch, min-heap, and a distributed fast path and slow path) continues on the web post.

## Key takeaways

- Clarify the variant first: static Top K is an algorithms question (sort or min-heap); the system design question is streaming Top K over an unbounded event stream.
- The real system serves several score functions (velocity, rolling count, cumulative count, revenue) over one stream, feeding thousands of country by category by window boards, so it needs a shared counting layer and incremental materialisation rather than recomputing every board.
- Typical targets: 100K to 1M events per second ingest, writes under 10 ms, Top K reads under 100 ms, windows of 1 hour, 24 hours and 7 days at once, K from 10 to 1000.
- Approximate counts with bounded error are fine for trending because the top of a skewed distribution is clear; a list lagging 1 to 2 minutes is acceptable.
- State what is out of scope: per-item rank far below K (a leaderboard problem), bot filtering and editorial overrides.

## Worth learning next

- Count-Min Sketch error bounds and Redis's Top-K and CMS data types
- Windowed aggregation with Kafka Streams or Flink

## Source

- Issue on the web: https://betterengineers.substack.com/p/system-design-of-top-k-elements
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fa265c4cd328f)
