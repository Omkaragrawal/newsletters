---
title: "OpenAI Burns Nvidia, Academia, and User Trust in One Week"
source: "Last Week in Plain English"
date: 2026-02-03
topic: nodejs
tags: [ai-news, security-releases, hono, bun, react, claude-code]
link: "https://ipenewsletter.substack.com/p/openai-burns-nvidia-academia-and"
gmail_thread: "19c22d787d2beeb7"
---

## Summary

Issue #239 argues that OpenAI is squeezing partners, products and users to cover about $1.4 trillion in infrastructure commitments. It covers ads arriving in ChatGPT's free and Go tiers, Nvidia's planned $100B investment in OpenAI shrinking after OpenAI's AWS Trainium deal, and Prism, an AI-first LaTeX editor built on the acquired Crixet with no way to turn the AI off. Tidbits cover build and UI performance write-ups, Microsoft scaling back Windows 11 AI features, Wikipedia's review of AI-assisted edits and a leak from a scam compound; the open-source pick is Edit Mind, and a release roundup flags a Hono security fix, React Server Components hardening and Bun's new Markdown parser.

## Key takeaways

- Hono 4.11.7 is a CVE fix: upgrade now if you use IP Restriction middleware, Cache middleware on Node/Bun/Deno, Serve Static with user-controlled paths on Cloudflare Workers, or render untrusted data in the JSX ErrorBoundary.
- React 19.0.4 to 19.2.4 add denial-of-service mitigations and harden Server Components and Server Actions, so they're worth taking in production.
- Bun 1.3.8 adds `Bun.markdown`, a fast CommonMark parser with HTML output and React rendering, and a `--metafile-md` build option that writes the bundle graph as Markdown for an LLM to review for bloat.
- ChatGPT ads are priced around $60 per thousand impressions (about four times Meta's US rate) with a $200k minimum commitment, and are targeted on conversation context; the author's point is that "we don't sell data" is beside the point when the context itself is what is sold.
- Hardware-for-equity deals (Nvidia with OpenAI, Nvidia with CoreWeave) are circular financing: chips go out, equity comes back, and both sides book growth.
- Wikipedia's 2025 review found AI useful for research and finding gaps, but two-thirds of AI-assisted edits failed verification, so pasting AI text creates more cleanup than value.
- A Gulp dev build dropped from 63 seconds to about 1 second by skipping Babel, Uglify, CSS minification and autoprefixing in dev mode.

## Links

### Headlines

- [Our approach to advertising and expanding access](https://openai.com/index/our-approach-to-advertising-and-expanding-access/) — OpenAI's announcement of testing labelled, context-targeted ads for free and Go users in the US, with paid tiers ad-free. (not read: fetch limit)
- [Introducing Prism](https://openai.com/index/introducing-prism/) — OpenAI's free cloud LaTeX workspace with GPT-5.2 built in for drafting, citations, equations and collaboration. (not read: fetch limit)

### TidBits

- [Speeding Up Local Builds with Gulp: A Case Study](https://javascript.plainenglish.io/speeding-up-local-builds-with-gulp-a-case-study-ff50dcb87396) — How conditionally disabling transpilation and minification in development cut a 63-second Gulp build to about one second. (not read: fetch limit)
- [That 900ms Lag Is Killing Your UX — Here's How We Fixed It](https://javascript.plainenglish.io/that-900ms-lag-is-killing-your-ux-heres-how-we-fixed-it-9be938963d0b) — Fixing a roughly 900ms interaction lag in a Next.js app by acting on user intent early instead of waiting on the network. (not read: fetch limit)
- [Generative AI and Wikipedia editing: What we learned in 2025](https://wikiedu.org/blog/2026/01/29/generative-ai-and-wikipedia-editing-what-we-learned-in-2025/) — Wiki Education's review of AI-assisted editing: helpful for research, but most AI-generated additions failed source verification. (not read: fetch limit)

## Packages and tools

- [hono](https://www.npmjs.com/package/hono) — Multi-runtime web framework; 4.11.7 fixes vulnerabilities in IP restriction, cache, static serving and JSX ErrorBoundary. · area: web-frameworks
- [react](https://www.npmjs.com/package/react) — UI library; 19.0.4 to 19.2.4 add DoS mitigations and harden Server Components. · area: frontend-ui
- [bun](https://github.com/oven-sh/bun) — JavaScript runtime and toolkit; 1.3.8 adds `Bun.markdown` and `--metafile-md` bundle reports for LLMs. · area: runtime
- [@angular/core](https://www.npmjs.com/package/@angular/core) — Angular framework; 21.1.2 fixes form submission touching hidden controls, language-service version detection and a router reload issue. · area: frontend-ui
- [astro](https://www.npmjs.com/package/astro) — Content-site framework; 5.17.0 adds async `parser()` in the file loader, `retainBody: false` for the glob loader, and configurable Sharp resize kernels. · area: frontend-ui
- [jotai](https://www.npmjs.com/package/jotai) — React state library; 2.17.0 removes `loadable`, `unstable_onInit` and `setSelf` ahead of v3. · area: frontend-ui
- [preact](https://www.npmjs.com/package/preact) — Lightweight React alternative; 10.28.3 fixes Suspense crashes and portal namespace inheritance. · area: frontend-ui
- [turbo](https://www.npmjs.com/package/turbo) — Turborepo monorepo build system; 2.8.1 brings config validation, JSONC fixes and small performance gains. · area: build-tooling
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent; 2.1.29 speeds up session resume, adds a `--from-pr` flag and fixes permissions prompts and IDE issues. · area: ai-llm
- [Mistral Vibe](https://github.com/mistralai/mistral-vibe) — Mistral's terminal coding agent; 2.0.2 moves to an agents architecture with subagents, custom slash commands and auto-updates. · area: ai-llm
- [Edit Mind](https://github.com/IliasHad/edit-mind) — MIT-licensed local-first video search: transcribes and analyses footage, stores embeddings in ChromaDB, runs in Docker. · area: ai-llm

## Worth learning next

- Auditing a Node.js service's Hono middleware usage against the 4.11.7 advisories.
- Perceived performance techniques (optimistic UI, prefetch on intent) for API-backed frontends.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/openai-burns-nvidia-academia-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c22d787d2beeb7)
