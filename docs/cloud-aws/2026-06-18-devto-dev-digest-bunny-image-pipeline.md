---
title: "How We Saved Big and Simplified Our Image Pipeline: Adopting bunny.net on DEV | DEV Digest"
source: "DEV Community Digest"
date: 2026-06-18
topic: cloud-aws
tags: [cdn, cloud-cost, edge-computing, ci-cd, sast, vibe-coding]
link: ""
gmail_thread: "19ed73d3df96aabf"
---

## Summary

A DEV Community digest led by DEV's own write-up of moving its media stack to bunny.net. DEV had several CDNs, a custom image proxy and raw uploads in S3, and cache misses from scrapers and RSS readers kept re-pulling originals, so egress and per-image transformation fees grew. They consolidated on one provider for delivery, on-the-fly transformation, permanent caching of variants and edge scripts. Other picks: a "Vibe Coding Bible" on structuring AI-written software, Tailwind CSS 4 utility-first styling, the weekly top-7 featured posts, a roundup of application security testing tools for CI/CD, a data-backed complaint about an AI content flagger, and a solstice narrative game.

## Key takeaways

- Uncached image variants are a hidden cost multiplier: every scraper or crawler request for a new size can mean an origin fetch (egress) plus a paid transformation. Permanently caching each optimised variant after first processing removes most of that.
- Put defaults at the edge, not only in app code: DEV's edge script gives avatars without a width 150x150 (1:1 crop) and thumbnails 400px, always sets automatic format (WebP/AVIF), and serves a branded placeholder when origin errors, so templates need no error handlers.
- Hide the provider behind one interface: DEV's Rails image service uses a strategy pattern keyed by an environment variable (Bunny, Cloudflare or Fastly), which makes switching CDNs a config change.
- Edge scripts are deployed from GitHub Actions with fine-grained tokens on each commit, so edge logic is versioned like app code.
- For AI-written code, the Vibe Coding Bible argues for immutable interfaces, tree-shaped module hierarchies and replacing modules wholesale instead of refactoring, since regenerating code is cheap.
- For security in CI/CD, combine two or three complementary scanners (SAST, DAST, dependency scanning) that developers will actually act on, rather than one tool that floods them with false positives.

## Links

- [How We Saved Big and Simplified Our Image Pipeline: Adopting bunny.net on DEV](https://dev.to/devteam/how-we-saved-big-and-simplified-our-image-pipeline-adopting-bunnynet-on-dev-3d53) — DEV's migration from multiple CDNs, an image proxy and S3 egress to bunny.net's optimizer, perma-cache and edge scripting; gives the edge defaults and the pluggable optimizer design but few hard cost numbers. A reader comment reports external images breaking after the switch.
- [Vibe Coding Bible: A Programming Paradigm for AI-Written Software](https://dev.to/evgeniy_kormin/vibe-coding-bible-a-programming-paradigm-for-ai-written-software-gp9) — Proposes rules for AI-authored code: immutable interfaces, strict tree hierarchies over dependency graphs, decomposition and module replacement instead of refactoring (not read: fetch limit).
- [Tailwind CSS4: Why Those Inline Styles Are Actually More Scalable](https://dev.to/cathylai/tailwind-css4-why-those-inline-styles-are-actually-more-scalable-a-senior-css-developers-guide-hdj) — Argues utility classes inside components stop stylesheets growing linearly and avoid global style regressions (not read: fetch limit).
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-1h65) — Weekly picks, including Gherkin as a structured format for AI specs, TLS fingerprinting surprises in cloud deployment, TanStack Start, and avoiding LLM batching errors (not read: fetch limit).
- [10 Application Security Testing Tools for Secure CI/CD Pipelines](https://dev.to/sambishop/10-application-security-testing-tools-for-secure-cicd-pipelines-lb1) — Despite the title, profiles five scanners (ZeroThreat.ai, Snyk, SonarQube, OWASP ZAP, Invicti) and recommends combining two or three that fit the pipeline without slowing builds.
- [A Company AI Flagged My Article As "Low Quality." I Ran the Numbers.](https://dev.to/xulingfeng/a-company-ai-flagged-my-article-as-low-quality-i-ran-the-numbers-then-i-ran-again-1h0p) — Analyses 347 automated flags from an internal AI moderation tool and argues it misidentifies human work with no appeal or accountability (not read: fetch limit).
- [Letters to Tomorrow: A June Solstice Game](https://dev.to/hemapriya_kanagala/letters-to-tomorrow-a-june-solstice-game-about-the-things-we-carry-into-tomorrow-1lnf) — A small narrative browser game built for the solstice (not read: fetch limit).

## Packages and tools

- [bunny.net](https://bunny.net) — CDN with an image optimizer (resize, crop, format negotiation), perma-cache and storage; DEV's new single media provider. · area: devops-infra
- [Bunny Edge Scripting](https://docs.bunny.net/scripting) — Runs TypeScript at the edge on Deno/V8 to rewrite requests and set image defaults. · area: devops-infra
- [Forem](https://github.com/forem/forem) — The open-source Rails app behind DEV, where the pluggable image optimizer lives. · area: web-frameworks
- [Fastly](https://www.fastly.com) — CDN DEV keeps for HTML edge caching. · area: devops-infra
- [Tailwind CSS](https://www.npmjs.com/package/tailwindcss) — Utility-first CSS framework, v4 discussed. · area: frontend-ui
- [TanStack Start](https://www.npmjs.com/package/@tanstack/react-start) — Type-safe full-stack React framework mentioned in the weekly picks. · area: web-frameworks
- [Snyk](https://snyk.io) — Dependency and code security scanning for CI/CD. · area: security
- [SonarQube](https://www.sonarsource.com/products/sonarqube/) — Static analysis for code quality and security. · area: security
- [OWASP ZAP](https://www.zaproxy.org) — Open-source dynamic application security scanner. · area: security

## Worth learning next

- CDN cache keys and variant explosion: how query-string sizes affect hit rate and egress on S3 + CloudFront.
- Adding SAST and dependency scanning to a Node.js GitHub Actions pipeline without slowing builds.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed73d3df96aabf)
