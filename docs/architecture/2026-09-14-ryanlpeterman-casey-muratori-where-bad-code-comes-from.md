---
title: "Casey Muratori: Surprises In Computer History And Where Bad Code Comes From"
source: "The Peterman Pod"
date: 2026-09-14
topic: architecture
tags: [code-quality, performance, conways-law, design-docs, software-history]
link: "https://www.developing.dev/p/casey-muratori-surprises-in-computer"
gmail_thread: "1a0a0090d39b472e"
---

## Summary

A long interview (full transcript in the email) with game developer Casey Muratori about computing history and code design. He traces the context of "premature optimization is the root of all evil" and the 1960s-70s software crisis, then argues that "clean code" rules like tiny functions and type-blind dynamic dispatch hurt performance, that bad code comes from designing up front without touching the real problem, and that Conway's law is the one durable law of software architecture. It ends with his views on vibe coding, game engineering versus big tech, and reading papers.

## Key takeaways

- The cheapest, highest-impact performance habit is awareness of the hardware and network (latency versus throughput, batching); with it you avoid early architectural choices that make a system serial and impossible to speed up later.
- You can postpone optimization only as long as you can still see a path to the code running well; when you cannot, stop and rethink the design.
- Bad code mostly comes from upfront design done without implementing anything: nobody holds every detail of a complex system in their head, so APIs end up as convoluted object graphs instead of one obvious call.
- A design doc is fine if it records what small experiments and prototypes proved, not guesses typed on paper before any code exists.
- Conway's law applies to any set of workers (people or agents) whose communication is slower than their internal processing: the problem split mirrors the communication structure.
- AI-written code is only as good as the reviewer: a trained engineer using AI produces far better code than someone shipping prompts straight to production.

## Links

- [Casey Muratori: Surprises In Computer History And Where Bad Code Comes From](https://www.developing.dev/p/casey-muratori-surprises-in-computer) — Episode page with timestamps and the full transcript. Links to his talks and podcast platforms were tracking links and are omitted. (not read: from issue text)

## Worth learning next

- Latency versus throughput and request batching in Node.js services (DataLoader, bulk APIs)
- Prototype-first design: spike, measure, then write the design doc
- Conway's law and team topology when splitting services or agent workflows

## Source

- Issue on the web: https://www.developing.dev/p/casey-muratori-surprises-in-computer
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0a0090d39b472e)
