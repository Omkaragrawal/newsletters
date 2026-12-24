---
title: "Why does AI forget what you said (and how to fix it) | DEV Digest"
source: "DEV Community Digest"
date: 2026-05-28
topic: llm-usage
tags: [context-window, llm-apis, microservices, resilience, ai-costs]
link: ""
gmail_thread: "19e6ef83d21ed194"
---

## Summary

DEV's digest for this day leads with two LLM basics posts: why models lose track of earlier details as the context window fills, and a GIF walkthrough of a single LLM API call. The backend picks are a reminder that minimal code isn't stable code without idempotency, timeouts and conflict checks, and a reality check on adopting microservices too early. Also included: an argument that AI coding costs are pushing Microsoft and Uber to scale back, the weekly featured-posts roundup and a zero-dependency TypeScript rewrite of the toastr notification library.

## Key takeaways

- Context loss is a capacity problem, not a bug: as conversations or documents grow, models lose earlier details and accuracy drops, so manage what goes into the window deliberately.
- LLM API calls are stateless JSON requests; watch tokenisation differences across languages, the hard max-tokens limit and the stop reason (so a truncated answer isn't a silent failure), and remember input and output tokens are priced differently.
- Deleting idempotency, timeouts and conflict detection to "simplify" a backend just moves the complexity into production incidents.
- Small teams usually do better with a modular monolith; split services only when specific scale or ownership signals show up.
- One post argues that ever-larger context windows earn providers money but make AI coding unaffordable, and points to persistent memory and compression as the way out.

## Links

- [Why does AI forget what you said (and how to fix it)](https://dev.to/aws/why-does-ai-forget-what-you-said-and-how-to-fix-it-52f6) — AWS community post on finite context windows, token saturation and managing input to keep answers accurate. (not read: fetch limit)
- [An LLM API call, in 4 GIFs](https://dev.to/jasmin/an-llm-api-call-in-4-gifs-33b1) — Visual walkthrough of stateless requests, tokenisation, max tokens, stop reasons and asymmetric input/output pricing. (not read: fetch limit)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-45na) — Roundup including a container in 60 lines of Go, tracing a shell command's lifecycle and AI agent failure modes for junior devs. (not read: fetch limit)
- [Minimal Code Doesn't Mean Stable Code](https://dev.to/adamthedeveloper/minimal-code-doesnt-mean-stable-code-4mbd) — Why idempotency, timeouts and conflict detection belong in backend code even when they make it longer. (not read: fetch limit)
- [You Don't Need Microservices (Yet): A Reality Check for Devs](https://dev.to/gavincettolo/you-dont-need-microservices-yet-a-reality-check-for-devs-54ec) — Costs of premature microservices and the signals that justify splitting a modular monolith. (not read: fetch limit)
- [If Microsoft and Uber can't afford AI coding, what chance do the rest of us have?](https://dev.to/jon_at_backboardio/if-microsoft-and-uber-cant-afford-ai-coding-what-chance-do-the-rest-of-us-have-4odn) — Argues large context loops are economically unsustainable and calls for persistent memory and compression. (not read: fetch limit)
- [Reviving a 12K+ Star Abandoned Library: toastr-next v3](https://dev.to/divyesh5981/reviving-a-12k-star-abandoned-library-toastr-next-v3-25mf) — Rewrite of toastr in TypeScript with no jQuery, dark mode, accessibility, a promise API and a 4 KB bundle. (not read: fetch limit)

## Packages and tools

- [toastr-next](https://www.npmjs.com/package/toastr-next) — Zero-dependency TypeScript rewrite of the toastr notification library (v3: dark mode, accessibility, promise API, ~4 KB). · area: frontend-ui

## Worth learning next

- Add idempotency keys and explicit timeouts to one of your Node.js webhook handlers.
- Check stop reasons and token usage in your own LLM API wrappers so truncation is logged, not silent.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6ef83d21ed194)
