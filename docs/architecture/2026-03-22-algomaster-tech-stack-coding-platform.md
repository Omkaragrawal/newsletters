---
title: "Tech Stack I used to build my coding platform (algomaster.io)"
source: "AlgoMaster (Ashish Pratap Singh)"
date: 2026-03-22
topic: architecture
tags: [nextjs, supabase, serverless, pgvector, sandboxing, saas]
link: "https://blog.algomaster.io/p/algomaster-tech-stack"
gmail_thread: "19d13ec60177770b"
---

## Summary

A solo founder's breakdown of the stack behind an interview-prep platform that serves
70,000+ users and about 300,000 requests a day for roughly $900 a month. It is a
Next.js 15 (App Router, TypeScript) app on Vercel, with Supabase for Postgres, auth and
storage, Payload CMS for course content, Stripe webhooks for entitlements, OpenAI
models, Whisper, ElevenLabs and pgvector for AI features, and a Docker-based code
runner on a single DigitalOcean droplet. Each choice comes with the reason it was
made, and the closing point is that shipping and iterating matter more than picking a
perfect stack.

## Key takeaways

- One Next.js codebase for UI and API routes on Vercel serverless (auto-scaling, git-push deploys, easy rollback) keeps a one-person platform manageable; add rate limits and spending caps to contain abuse and cost.
- Supabase Row-Level Security policies enforce "users see only their own rows" in the database itself, so direct API calls can't bypass the app's checks; a read replica cuts read latency for global users.
- Stripe flow: subscription created, webhook hits a Next.js route, handler updates entitlements in Supabase; cancellation and expiry webhooks revoke access. Localised pricing comes from Vercel's geolocation headers mapped to currencies.
- Keep RAG embeddings in Postgres with pgvector instead of a separate vector DB, and re-embed content from CMS create/update hooks so the index never goes stale.
- Run untrusted user code in a fresh, ephemeral Docker container per execution with strict time and memory limits, destroyed right after, on a separate host from the app.
- Route cheap high-frequency AI tasks to small models and judging or system-design evaluation to larger ones; generate expensive TTS audio once and cache it in storage.

## Links

- [AlgoMaster.io](https://algomaster.io) — The interview-prep platform described in the post (courses, algorithm visualisations, in-browser code runner, AI features). (not read: fetch limit)

## Packages and tools

- [Next.js](https://www.npmjs.com/package/next) — React full-stack framework (v15, App Router) used for both UI and API routes, with SSR for SEO. · area: web-frameworks
- [typescript](https://www.npmjs.com/package/typescript) — Used across the 1,000+ file codebase, especially to catch API boundary mismatches. · area: build-tooling
- [shadcn/ui](https://github.com/shadcn-ui/ui) — Copy-into-your-repo React components you own and customise. · area: frontend-ui
- [tailwindcss](https://www.npmjs.com/package/tailwindcss) — Utility-first CSS used for all styling. · area: frontend-ui
- [Supabase](https://supabase.com/) — Hosted Postgres with auth (email, Google, GitHub OAuth), S3-compatible storage, SQL editor, RLS and read replicas. · area: databases-orms
- [Payload](https://github.com/payloadcms/payload) — Headless TypeScript-native CMS that generates an admin panel and REST/GraphQL APIs from schemas; stored in its own Postgres schema. · area: web-frameworks
- [stripe](https://github.com/stripe/stripe-node) — Stripe payments and subscriptions, driven by webhooks. · area: http-networking
- [Vercel AI SDK](https://www.npmjs.com/package/ai) — Model-switching layer with streaming responses to the client. · area: ai-llm
- [Whisper](https://github.com/openai/whisper) — OpenAI speech-to-text used for spoken answers in interview practice. · area: ai-llm
- [pgvector](https://github.com/pgvector/pgvector) — Postgres extension storing embeddings for the RAG chatbot. · area: databases-orms
- [ElevenLabs](https://elevenlabs.io/) — Text-to-speech API for audio versions of lessons. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — AI coding agent used throughout development. · area: ai-llm
- [monaco-editor](https://www.npmjs.com/package/monaco-editor) — The VS Code editor component, used for in-browser coding. · area: frontend-ui
- [Docker](https://www.docker.com) — Ephemeral, resource-limited containers for running user code. · area: devops-infra
- [DigitalOcean](https://www.digitalocean.com) — Droplet hosting the self-managed code execution service. · area: devops-infra
- [d3](https://www.npmjs.com/package/d3) — SVG-level control for step-by-step algorithm animations. · area: frontend-ui
- [Mermaid](https://mermaid.js.org/) — Text-defined diagrams in course content. · area: frontend-ui
- [recharts](https://www.npmjs.com/package/recharts) — React charts for analytics and progress dashboards. · area: frontend-ui
- [Excalidraw](https://github.com/excalidraw/excalidraw) — Whiteboard for sketching system designs. · area: frontend-ui
- [Vercel](https://vercel.com/) — Hosting with edge routing, serverless functions and automatic deploys. · area: devops-infra
- [PostHog](https://posthog.com) — Open-source product analytics with feature flags. · area: observability
- [Resend](https://www.npmjs.com/package/resend) — Transactional email (login links, reply notifications). · area: utilities
- [BlockNote](https://www.npmjs.com/package/@blocknote/core) — Notion-like block editor for React, used for course notes. · area: frontend-ui
- [Zustand](https://www.npmjs.com/package/zustand) — Minimal client-side state management, chosen over Redux. · area: frontend-ui

## Worth learning next

- Postgres Row-Level Security policies and how to test them.
- Safe sandboxing for untrusted code: container limits, seccomp, gVisor or Firecracker.
- Idempotent Stripe webhook handling for subscription entitlements.

## Source

- Issue on the web: https://blog.algomaster.io/p/algomaster-tech-stack
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d13ec60177770b)
