---
title: "Acceleration whiplash 📉"
source: "Refactoring"
date: 2026-06-24
topic: engineering-career
tags: [ai-adoption, developer-productivity, code-review, dora-metrics, software-quality]
link: "https://refactoring.fm/p/acceleration-whiplash"
gmail_thread: "19ef895b369d3444"
---

## Summary

Luca Rossi reviews Faros AI's "Acceleration Whiplash" research, one of the largest studies of AI coding so far
(22K+ developers across 4K+ teams), which tracks AI's effect on every SDLC stage rather than just activity. Its
headline: volume is up and quality is down, and this now holds for high-performing teams too, not just average
ones. He compares it with the State of Software Delivery and DORA's AI-assisted development report and argues that
starting work is now easy while finishing it is harder than ever. The email cuts off (paid) at the sections on
broken code reviews, production quality and the way forward.

## Key takeaways

- Lead time = WIP / throughput: AI raised work started (+67% PRs touched per day, +18% separate tasks) but not throughput, so lead time rose about 480%, with about 80% more waiting between pipeline stages.
- The last mile got worse: +26% tasks stalled 7+ days, +14% work restarts per developer, and 12% fewer deployments per week.
- "AI is an amplifier" no longer explains the averages: Faros found high-performing teams see the same downstream quality degradation as median teams.
- Code review is the bottleneck holding throughput flat, so limiting WIP and fixing review flow matters more than generating more code.

## Links

- [The Acceleration Whiplash (Faros AI research)](https://www.faros.ai/research/ai-acceleration-whiplash) — Faros AI's report on AI's downstream impact across 22K+ developers; the issue links it via a redirect, matched by title. (not read: fetch limit)
- [Faros AI](https://www.faros.ai/) — Engineering intelligence platform that produced and shared the report. (not read: fetch limit)

## Packages and tools

- [Faros AI](https://www.faros.ai/) — Engineering metrics/intelligence platform measuring delivery across the SDLC. · area: observability

## Worth learning next

- Little's Law applied to engineering flow: WIP limits and lead time.
- DORA metrics and how to track deployment frequency and lead time for a backend team adopting agents.

## Source

- Issue on the web: https://refactoring.fm/p/acceleration-whiplash
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ef895b369d3444)
