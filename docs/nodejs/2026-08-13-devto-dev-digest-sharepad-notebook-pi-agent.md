---
title: "I Built a Notebook for Sharing Notes That Doesn't Ask You to Sign Up First | DEV Digest"
source: "DEV Community Digest"
date: 2026-08-13
topic: nodejs
tags: [dev-digest, coding-agents, typescript, algorithms, nextjs, authentication]
link: ""
gmail_thread: "19ffc1ed6e6ecbfc"
---

## Summary

A DEV Community digest of seven posts. The useful ones for a backend engineer are a no-signup markdown notebook (SharePad) whose edit rights rest on a hashed secret token instead of user accounts, a JavaScript walkthrough of breadth-first search as shortest path on a social graph, a 100-hour comparison of the minimal Pi coding agent against Claude Code with a small cost benchmark, and a production write-up of the is-kit TypeScript type-guard library. The rest is a serialized fiction piece, a non-developer building a site with AI from a phone, and an alternate-history essay that ships an AI simulation tool.

## Key takeaways

- Accountless ownership pattern: generate a 32-byte edit token server-side, store only its SHA-256 hash, show the token once to the creator and require it for every write, while the read link stays public.
- On the same DeepSeek V4 Flash model, the Pi harness passed 20 of 30 tasks at about $0.028 per success versus Claude Code's 16 of 30 at about $0.195, so the harness, not just the model, drives cost and success rate.
- Pi trades safety for flexibility: four tools, 300+ models across 20+ providers, and extensions with full system access and no permission system; Claude Code brings sub-agents, plan mode, MCP and permission modes but only runs Claude models.
- Unweighted shortest path is BFS with a queue and a visited set; switch to Dijkstra when edges have costs, and remember `Array.prototype.shift()` is O(n) in JavaScript, so use an index pointer or a real queue (or bidirectional BFS) on big graphs.
- Wrapping a small type-guard library (`define<T>`, `or`, `equalsKey`) behind application-owned helpers gives consistent runtime narrowing of `unknown` without scattering unsafe `as` casts.

## Links

- [I Built a Notebook for Sharing Notes That Doesn't Ask You to Sign Up First](https://dev.to/varshithvhegde/i-built-a-notebook-for-sharing-notes-that-doesnt-ask-you-to-sign-up-first-2ldd) — SharePad shares multi-page markdown notebooks through one link, with optional password, expiry, comments and PDF print. Built on Next.js 16, Supabase Postgres, Tailwind 4, a react-markdown pipeline with GFM, highlighting and sanitising, and Cloudflare R2 for images; ownership is a once-shown edit token stored only as a SHA-256 hash.
- [How Many Introductions Away Are You From Pedro Pascal? A Practical Introduction to Graph Search](https://dev.to/ale3oula/how-many-introductions-away-are-you-from-pedro-pascal-a-practical-introduction-to-graph-search-5bfg) — Models friendships as an undirected adjacency list in JavaScript and finds degrees of separation with BFS; points to Dijkstra with a priority queue for weighted links, and commenters flag the O(n) `queue.shift()` cost and suggest bidirectional BFS.
- [24 Cups, 36 Seats — The Bartender's Ledger](https://dev.to/xulingfeng/24-cups-36-seats-the-bartenders-ledger-40aj) — An episode of a serialized fiction series about a laid-off worker running a café; AI and system monitoring appear only as themes.
- [I Tried Building a Website With AI From My Phone](https://dev.to/chizurumchidimma/i-tried-building-a-website-with-ai-from-my-phone-4a80) — A personal site built from a phone chat with an unnamed AI tool using voice and short prompts; specific feedback gave better results, but the small screen made layout judgement hard.
- [Pi Agent vs Claude Code After 100 Hours of Real Use](https://dev.to/composiodev/pi-agent-vs-claude-code-after-100-hours-of-real-use-1dfp) — Compares the MIT-licensed minimal Pi harness with Claude Code on features, safety and pricing, plus a 30-task eval on the same model (Pi 20/30 at $0.028 per success, Claude Code 16/30 at $0.195). The author scores Pi narrowly ahead but keeps Claude Code as the daily driver and uses Pi for custom workflows, local models and cost-sensitive work.
- [is-kit Reached 50 Stars: Here's How We Use It in Production](https://dev.to/nyaomaru/is-kit-reached-50-stars-heres-how-we-use-it-in-production-2i5b) — A dependency-free TypeScript library for reusable type guards built from `define<T>` and combinators such as `or` and `equalsKey`; used behind app-owned helpers in a product with over 100,000 users.
- [What If One Small Change Rewrote 1,000 Years of History?](https://dev.to/alirezaai/what-if-one-small-change-rewrote-1000-years-of-history-281n) — Speculates on an internet in Rome in 100 AD and presents "The Butterfly Effect", an open-source Next.js, TypeScript and shadcn/ui app that uses AI to generate historical checkpoints and concept art.

## Packages and tools

- [SharePad](https://github.com/Varshithvhegde/sharepad) — No-signup shareable markdown notebooks with token-based edit rights · area: utilities
- [react-markdown](https://www.npmjs.com/package/react-markdown) — Renders markdown as React components; used with remark-gfm, rehype-highlight and rehype-sanitize in SharePad · area: frontend-ui
- [Supabase](https://github.com/supabase/supabase) — Hosted Postgres platform used as SharePad's store · area: databases-orms
- [Pi](https://github.com/earendil-works/pi) — Minimal open-source terminal coding agent with four tools and 300+ models across many providers · area: ai-llm
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's terminal coding agent with sub-agents, plan mode, MCP and permission modes · area: ai-llm
- [is-kit](https://www.npmjs.com/package/is-kit) — Composable, dependency-free TypeScript type guards (`define`, `or`, `equalsKey`) · area: data-validation

## Worth learning next

- Capability-URL and hashed-token designs for accountless sharing, and how they compare with signed URLs and short-lived JWTs.
- Benchmarking coding-agent harnesses on your own tasks (pass rate and cost per success) before choosing tooling.
- Runtime validation at Node.js API boundaries: type guards versus schema libraries like Zod.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ffc1ed6e6ecbfc)
