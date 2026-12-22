---
title: "AI Skills with Matt Pocock"
source: "The Pragmatic Engineer"
date: 2026-09-17
topic: llm-usage
tags: [agent-skills, coding-agents, context-engineering, tdd, software-fundamentals]
link: "https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock"
gmail_thread: "1a0af2897907003e"
---

## Summary

A podcast episode with TypeScript educator Matt Pocock on how he plans, delegates and course-corrects with coding agents using small reusable skills such as "grill-me" and "wayfinder", and why classic software fundamentals matter more with agents. It also covers his path from voice teacher to developer, the Total TypeScript business, local versus cloud agents, and whether agents need TDD.

## Key takeaways

- The "grill-me" skill is tiny: it tells the agent to interview you relentlessly about the task before building, which surfaces missing requirements early.
- Agents handle tactical programming well, leaving engineers to work at the strategic level (borrowing Ousterhout's tactical versus strategic programming).
- "Leading words" from classic books steer agents: asking for a "tracer bullet" (an end-to-end golden path first) stopped the agent building layer by layer and introducing bugs between layers.
- Split work across separate contexts to keep the agent in its "smart zone" instead of one long degrading session.
- Optimise the codebase for a colleague with no memory every morning ("Memento-driven development"): agents start fresh each session, and readable, well-structured code is exactly what fundamentals always aimed for.
- Rather than mandating TDD, ask the agent to produce proof that its code works; failing tests mainly help humans with short working memory.
- Cloud agents keep running after the laptop closes and can be shared by a team, which is why he is moving off a local setup.

## Links

- [AI Skills with Matt Pocock](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock) — Episode page with transcript, timestamps and references. (not read: from issue text)
- [What is "loop engineering"?](https://newsletter.pragmaticengineer.com/p/what-is-loop-engineering) — Related deep dive on running agents in loops. (not read: from issue text)
- [Context engineering with Dex Horthy](https://newsletter.pragmaticengineer.com/p/context-engineering-with-dex-horthy) — Related episode on managing agent context. (not read: from issue text)
- [The Philosophy of Software Design, with John Ousterhout](https://newsletter.pragmaticengineer.com/p/the-philosophy-of-software-design) — Source of the tactical versus strategic programming distinction. (not read: from issue text)
- [TDD, AI agents and coding with Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent) — Another take on TDD with agents. (not read: from issue text)
- [Formal methods with Hillel Wayne](https://newsletter.pragmaticengineer.com/p/formal-methods-with-hillel-wayne) — Referenced episode on formal methods. (not read: from issue text)
- [The third golden age of software engineering, with Grady Booch](https://newsletter.pragmaticengineer.com/p/the-third-golden-age-of-software) — Referenced episode on AI and the history of software engineering. (not read: from issue text)
- [Software architecture with Grady Booch](https://newsletter.pragmaticengineer.com/p/software-architecture-with-grady-booch) — Referenced episode on architecture. (not read: from issue text)
- [Everything is a Ralph loop](https://ghuntley.com/loop) — Essay on running an agent in a simple repeated loop until the task is done. (not read: from issue text)
- [AI Hero](https://www.aihero.dev) — Matt Pocock's course on building with AI. (not read: from issue text)
- [Total TypeScript](https://www.totaltypescript.com) — His TypeScript course. (not read: from issue text)
- [The Pragmatic Programmer](https://www.amazon.com/Pragmatic-Programmer-journey-mastery-Anniversary/dp/0135957052) — Book where the tracer bullet idea comes from. (not read: from issue text)
- [A Philosophy of Software Design](https://www.amazon.com/Philosophy-Software-Design-2nd/dp/173210221X) — Ousterhout's book on deep modules and strategic programming. (not read: from issue text)
- [Domain-Driven Design](https://www.amazon.com/Domain-Driven-Design-Tackling-Complexity-Software/dp/0321125215) — Evans' book, recommended as a source of vocabulary for guiding agents. (not read: from issue text)

## Packages and tools

- [XState](https://stately.ai/docs/xstate) — State machine and statechart library for JavaScript, mentioned in his background. · area: utilities
- [Turbopack](https://vercel.com/blog/turbopack) — Vercel's Rust-based bundler, mentioned from his time at Vercel. · area: build-tooling

## Worth learning next

- Writing small, single-purpose agent skills (interview, plan, verify) for your repo
- Tracer-bullet development: shipping a thin end-to-end slice first
- Making a Node.js codebase agent-friendly: clear module boundaries, docs next to code, fast tests

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0af2897907003e)
