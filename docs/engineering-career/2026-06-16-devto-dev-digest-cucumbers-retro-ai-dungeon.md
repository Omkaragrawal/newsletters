---
title: "Cucumbers, building a retro AI dungeon, the real value of tech communities, and more!"
source: "DEV Community"
date: 2026-06-16
topic: engineering-career
tags: [digest, tech-communities, bdd, llm-costs, tls, catastrophic-forgetting]
link: "https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1h65"
gmail_thread: "19ed2167b8acdc2b"
---

## Summary

DEV's weekly newsletter shares its top seven posts: a reflection on what tech communities really give you, a case for Gherkin over Markdown as a spec format for AI workflows, how Google built a retro dungeon game that teaches generative AI with Gemma 4 running client-side, a weekend project that turned into a deep dive on TLS fingerprinting and IP reputation, TanStack Start's type-safe server functions, prompt batching that made an LLM app more expensive, and the mechanics of catastrophic forgetting. DEV also describes moving its image pipeline from a multi-CDN setup to bunny.net.

## Key takeaways

- Gherkin's Given/When/Then structure can be a tighter spec than free-form Markdown for AI coding workflows because each scenario is a checkable behaviour.
- Batching prompts to save money can backfire: when one item in a batch fails or needs a retry, the fallback can reprocess the whole batch, raising cost and latency; design the fallback per item.
- A request can be judged before your code sees it: TLS fingerprints and IP reputation at the CDN or WAF can block clients that "worked on my machine".
- Catastrophic forgetting: fine-tuning a network on a new task can wipe out most of its performance on the old one, because the same weights are overwritten.
- Collapsing a multi-CDN image pipeline into one provider (bunny.net) simplified DEV's stack and cut its media bill.

## Links

- [How we saved big and simplified our image pipeline adopting bunny.net](https://dev.to/devteam/how-we-saved-big-and-simplified-our-image-pipeline-adopting-bunnynet-on-dev-3d53) — DEV's write-up on replacing a complex multi-CDN image setup. (not read: fetch limit)
- [The Most Valuable Thing I Found in Tech Wasn't an Opportunity](https://dev.to/hemapriya_kanagala/the-most-valuable-thing-i-found-in-tech-wasnt-an-opportunity-2j83) — Personal reflection on what community connections gave the author beyond career openings. (not read: fetch limit)
- [It's Time We All Eat Some More Cucumber!](https://dev.to/sebs/its-time-we-all-eat-some-cucumber-16ic) — Argues Gherkin is a better spec format than Markdown for AI workflows, with examples. (not read: fetch limit)
- [How We Built AIventure, an AI-Powered Retro Dungeon](https://dev.to/googleai/how-we-built-aiventure-an-ai-powered-retro-dungeon-2f54) — From prototype to running Gemma 4 entirely in the browser for a game that teaches GenAI concepts. (not read: fetch limit)
- [It Worked on My Machine (Literally)](https://dev.to/cseeman/it-worked-on-my-machine-literally-4ekn) — A weekend project that led into TLS fingerprinting, IP reputation and what happens to a request before your code. (not read: fetch limit)
- [TanStack Start Is Kind of a Big Deal](https://dev.to/erikch/tanstack-start-is-kind-of-a-big-deal-4nec) — Server functions, typed search params and end-to-end type safety, compared with Next.js and Nuxt. (not read: fetch limit)
- [When Prompt Batching Made My LLM App More Expensive](https://dev.to/ahikmah/when-prompt-batching-made-my-llm-app-more-expensive-5gf5) — A batching optimisation that backfired and the fallback redesign that fixed cost and latency. (not read: fetch limit)
- [The Anatomy of Catastrophic Forgetting](https://dev.to/saptarshisarkar/the-anatomy-of-catastrophic-forgetting-2e0i) — Why networks lose earlier tasks after learning new ones and why it is hard to prevent. (not read: fetch limit)

## Packages and tools

- [bunny.net](https://bunny.net/) — CDN and image optimisation service DEV moved to. · area: devops-infra
- [@tanstack/react-start](https://www.npmjs.com/package/@tanstack/react-start) — TanStack Start full-stack React framework with type-safe server functions. · area: web-frameworks
- [Gemma](https://ai.google.dev/gemma) — Google's open models; Gemma 4 runs client-side in the AIventure game. · area: ai-llm
- [Cucumber](https://cucumber.io/) — BDD tool that runs Gherkin specifications. · area: testing

## Worth learning next

- Write one feature of a Node.js API as Gherkin scenarios and give them to a coding agent as the spec, then compare with a Markdown spec.
- Look at how your LLM calls handle partial batch failures and retries.

## Source

- Issue on the web: https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1h65
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed2167b8acdc2b)
