---
title: "The Pulse: new trend of building \"internal vibe-coding apps\" at tech companies"
source: "The Pragmatic Engineer"
date: 2026-10-15
topic: llm-usage
tags: [internal-tools, ai-adoption, developer-productivity, ai-infrastructure]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-new-trend-of-building-internal-aeb"
gmail_thread: "1a1408bb15f6e905"
---

## Summary

This free excerpt from The Pulse describes how Ramp and Stripe built their own AI app builders so that non-engineers can create internal tools. Ramp's Glass, made by a small team, lets staff connect internal systems as data sources and share the apps they build; it is now part of new-hire onboarding and has since been released as an external product. Stripe's Harbor, an AI prototyping tool, was built by one engineer in about six weeks. Gergely Orosz lists why companies build these instead of buying a vendor tool, and expects more companies that already run their own coding-agent infrastructure to do the same.

## Key takeaways

- A first version can be cheap: one or two engineers over a few weeks, which is small for a company with hundreds of engineers.
- Keeping the builder internal makes it safer to expose internal data sources than with a third-party vibe-coding tool.
- Generated apps can follow the company's own design system, which outside tools do poorly by default.
- Adoption can be very high when the tool is part of onboarding; at Ramp nearly every non-engineer builds their own tools.
- Building it in-house can take about as long as a vendor's compliance review and price negotiation.
- Engineers who build these tools gain AI infrastructure experience that is hard to hire for.

## Links

- [Lovable](https://lovable.dev/) — The AI app builder the article uses as the reference point for these internal tools, which it calls internal Lovables. (not read: failed)
- [Ramp Glass](https://ramp.com/glass) — The product page for Glass, which Ramp has now released externally as an AI workspace after building it for internal use. (not read: failed)
- [Harbor: Stripe's AI-assisted prototyping tool](https://stripe.dev/blog/harbor-stripes-ai-assisted-prototyping-tool) — Stripe's engineering blog post on Harbor, the internal prototyping tool one engineer built in about six weeks. (not read: failed)

## Packages and tools

- [Lovable](https://lovable.dev/) — AI vibe-coding tool for building web apps from prompts · area: ai-llm
- [Glass](https://ramp.com/glass) — Ramp's AI app builder for non-engineers, connected to internal data sources and now sold externally · area: ai-llm
- [Harbor](https://stripe.dev/blog/harbor-stripes-ai-assisted-prototyping-tool) — Stripe's internal AI-assisted prototyping tool · area: ai-llm
- [Replit](https://replit.com/) — Hosted vibe-coding and prototyping platform, named as a vendor alternative to building in-house · area: ai-llm
- [Retool](https://retool.com/) — Internal-tools builder, named as another vendor alternative · area: frontend-ui

## Worth learning next

- Sketch how an internal app builder would sandbox generated apps and control access to internal APIs and data connectors.
- Look at the security side of letting non-engineers ship internal tools: auth, least-privilege data access and audit logging.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-new-trend-of-building-internal-aeb
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1408bb15f6e905)
