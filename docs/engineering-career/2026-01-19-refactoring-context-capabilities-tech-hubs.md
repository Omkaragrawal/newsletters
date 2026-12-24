---
title: "Context, capabilities, and tech hubs"
source: "Refactoring"
date: 2026-01-19
topic: engineering-career
tags: [context-engineering, devops, continuous-delivery, engineering-culture, career]
link: "https://refactoring.fm/p/context-capabilities-and-tech-hubs"
gmail_thread: "19bd54743567af7e"
---

## Summary

Monday Ideas #191 has three short items. First, a mental model for context engineering that applies to humans and AI alike: separate task instructions (what) from procedures and principles (how), and keep growing the second. Second, the technical capabilities from the book Accelerate that research tied to delivery performance, as a checklist. Third, takeaways from an interview with Salvatore "antirez" Sanfilippo on building a world-class engineering career from Sicily rather than a tech hub.

## Key takeaways

- Treat context as two layers: task-specific instructions (what to do) and shared procedures and principles (how it is done here: tests, instrumentation, feature flags, naming). Aim to shrink the first and grow the second, so neither people nor agents need "write tests" in every ticket or prompt.
- When output is wrong, ask whether context was missing before blaming sloppiness; fix the output and also improve the inputs, so the context system improves through a feedback loop.
- Accelerate's capability checklist: everything in version control, reliable automated tests, deliberate test-data management, CI, trunk-based development with at least daily merges, continuous delivery, continuous deployment (decoupling deploy from release with canaries), security shifted left, loosely coupled architecture and empowered teams.
- Antirez's view: you can be an excellent engineer anywhere, but being in a hub mainly increases earnings; beyond a comfortable income (about EUR 4,000 a month in Italy for him) extra money adds little wellbeing.

## Links

- Refactoring's context engineering guide — The full guide published late last year that the first item builds on; embedded in the email without a clean URL. (not read: fetch limit)
- [Accelerate (review and summary)](https://refactoring.fm/p/accelerate) — Refactoring's summary of the Forsgren, Humble and Kim book on what drives software delivery performance. (not read: fetch limit)
- Refactoring's guide to testing — Linked from the automated-testing bullet through a tracking redirect only. (not read: fetch limit)
- Continuous deployment to production — Refactoring article linked from the continuous-deployment bullet through a redirect only. (not read: fetch limit)
- Canary releases — Article on decoupling deploy from release, linked through a redirect only. (not read: fetch limit)
- Shift left on security — Further reading on automated security checks in the pipeline, linked through a redirect only. (not read: fetch limit)
- [Monoliths vs microservices](https://refactoring.fm/p/monoliths-vs-microservices) — Refactoring's piece on when each architecture fits. (not read: fetch limit)
- Team Topologies — The book on team types and interaction modes cited for empowered teams, linked through a redirect only. (not read: fetch limit)
- [Open-source, complexity and AI coding, with Salvatore "antirez" Sanfilippo](https://refactoring.fm/p/open-source-complexity-and-ai-coding) — The full interview with the creator of Redis on open source, fighting complexity and coding with AI. (not read: fetch limit)

## Worth learning next

- Writing a CLAUDE.md or AGENTS.md that captures a team's "how" (testing, flags, logging conventions) for a Node.js service.
- Trunk-based development with feature flags and canary deploys on Kubernetes.

## Source

- Issue on the web: https://refactoring.fm/p/context-capabilities-and-tech-hubs
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bd54743567af7e)
