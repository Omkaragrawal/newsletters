---
title: "Building Claude Code with Boris Cherny"
source: "The Pragmatic Engineer"
date: 2026-03-04
topic: llm-usage
tags: [claude-code, coding-agents, plan-mode, code-review, agentic-search, engineering-culture]
link: "https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny"
gmail_thread: "19cba108efbeb765"
---

## Summary

Gergely Orosz interviews Boris Cherny, creator and head of Claude Code at Anthropic and previously a principal engineer at Meta, on how Claude Code grew from a side project into a core tool and how he works with it daily. The episode covers parallel agents, plan-first workflows, PR structure and deterministic review patterns, how the agent finds context in large codebases, how Claude Cowork was built, and how the engineer's role shifts as coding becomes accessible to everyone. The mail lists ten observations, related deep dives and every reference from the episode.

## Key takeaways

- Plan first, then let the agent one-shot: Boris runs about five Claude instances in separate checkouts, starts each in plan mode, iterates on the plan, then lets it implement; he ships 20 to 30 PRs a day this way.
- Claude Code's "agentic search" is model-driven glob and grep, which beat local vector databases and recursive model-based indexing (those suffered from stale indexes and permission complexity).
- Codebase hygiene matters to agents as much as humans: half-finished migrations with two frameworks confuse models, so finish every migration you start; at Meta he measured a double-digit-percent productivity effect from code quality.
- Automate repeated review feedback: log each recurring review comment, and once a pattern shows up 3 to 4 times, turn it into a lint rule.
- The Claude Code team replaced PRDs with working prototypes, building hundreds before shipping a feature.
- Claude Cowork took about 10 days to build; most of the work was safety for non-technical users (classifiers, a shipped VM, OS-level protection against accidental file deletion, a rethought permission model).
- With parallel agents the scarce skill becomes fast context switching rather than long deep-focus sessions; Anthropic gives everyone the same "Member of Technical Staff" title so anyone may do product, design or infra work.
- Fixing developer infrastructure can be the highest-leverage move: at Instagram he left his product team to fix broken click-to-definition and type checking and to lead REST-to-GraphQL and monolith migrations.

## Links

### Related Pragmatic Engineer deep dives

- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Deep dive from interviews with the founding engineers: TypeScript with React/Ink, Yoga and Bun, a deliberately thin local architecture with a permission system, and heavy AI-assisted prototyping; the rest is for paid subscribers. (partly read: paywall)
- [How Anthropic built Artifacts](https://newsletter.pragmaticengineer.com/p/how-anthropic-built-artifacts) — How a prototype demoed internally became Artifacts in about three months, covering its stack, sandboxing and use of Claude to build it; the later sections are paywalled. (partly read: paywall)
- [How Codex is built](https://newsletter.pragmaticengineer.com/p/how-codex-is-built) — Companion deep dive on OpenAI's Codex coding agent. (not read: fetch limit)
- [Real-world engineering challenges: building Cursor](https://newsletter.pragmaticengineer.com/p/cursor) — Interview with Cursor cofounder Sualeh Asif on Cursor's stack, how autocomplete and chat work without storing source on the server, and Anyrun, the Rust service that launches cloud agents; cut off by the paywall. (partly read: paywall)

### Mentioned in the episode

- [Boris Cherny's website](https://borischerny.com) — Personal site of the guest. (not read: fetch limit)
- [React](https://react.dev) — The UI library Boris and Claude Code's terminal UI build on. (not read: fetch limit)
- [Inside Meta's Engineering Culture: Part 1](https://newsletter.pragmaticengineer.com/p/facebook) — Earlier deep dive on how Meta's engineering organisation works. (not read: fetch limit)
- [Inside Meta's Engineering Culture: Part 2](https://newsletter.pragmaticengineer.com/p/facebook-2) — Second part of that series. (not read: fetch limit)
- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Rich Sutton's essay that general methods which scale with compute beat hand-built domain knowledge; cited for why simple grep beat clever indexing. (not read: fetch limit)
- [Marc Andreessen: The real AI boom hasn't even started yet](https://www.lennysnewsletter.com/p/marc-andreessen-the-real-ai-boom) — Lenny's Podcast episode with Marc Andreessen on the AI cycle. (not read: fetch limit)
- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's agent product for non-engineers, built on Claude Code. (not read: fetch limit)
- [Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler) — 16 Claude agents ran in parallel loops, coordinating through git-based task locks without supervision, and wrote a roughly 100,000-line Rust C compiler that builds Linux 6.9 on x86, ARM and RISC-V; the lessons are that agents need near-perfect tests and that a known-good reference (GCC) lets one huge task be split for parallel work.
- [Introducing Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6) — Anthropic's model release announcement referenced in the episode. (not read: fetch limit)
- [Programming TypeScript](https://www.amazon.com/Programming-TypeScript-Making-JavaScript-Applications/dp/1492037656) — Boris's O'Reilly book on scaling JavaScript apps with TypeScript. (not read: fetch limit)
- [A General Theory of Reactivity](https://kriskowal.gitbooks.io/gtor/content/intro.html) — Kris Kowal's essay on promises, streams and other async primitives; one of Boris's recommendations. (not read: fetch limit)
- [The Three-Body Problem](https://www.amazon.com/Three-Body-Problem-Cixin-Liu/dp/0765382032) — Cixin Liu's science-fiction novel, a book recommendation. (not read: fetch limit)
- [Accelerando](https://www.amazon.com/Accelerando-Singularity-Charles-Stross/dp/0441014151) — Charles Stross's novel about the singularity, a book recommendation. (not read: fetch limit)
- [Functional Programming in Scala](https://www.amazon.com/Functional-Programming-Second-Michael-Pilquist-ebook/dp/B0C4LX999T) — Book on functional programming, a recommendation. (not read: fetch limit)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent, the episode's subject. · area: ai-llm
- [Electron](https://www.npmjs.com/package/electron) — Desktop app framework mentioned in the Cowork discussion. · area: frontend-ui
- [Ink](https://www.npmjs.com/package/ink) — React renderer for terminal UIs, part of Claude Code's stack. · area: cli-terminal
- [Bun](https://github.com/oven-sh/bun) — JavaScript runtime used by Claude Code. · area: runtime
- [Asana](https://asana.com) — Work-management tool mentioned in the episode. · area: utilities

## Worth learning next

- Try a plan-mode-first workflow with two or three parallel checkouts (git worktrees) on a Node.js service.
- Turning recurring PR comments into ESLint rules or CI checks.
- Why grep-style agentic search can beat vector indexes for code, and when RAG over code still helps.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cba108efbeb765)
