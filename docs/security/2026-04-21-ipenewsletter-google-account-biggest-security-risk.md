---
title: "Your Google Account Is Now Your Biggest Security Risk."
source: "Last Week in Plain English"
date: 2026-04-21
topic: security
tags: [oauth, supply-chain-security, vercel, data-privacy, release-notes]
link: "https://ipenewsletter.substack.com/p/your-google-account-is-now-your-biggest"
gmail_thread: "19daf613edb71d06"
---

## Summary

Weekly dev news with commentary. The lead story is the Vercel breach: attackers got in through Context.ai, a third-party AI office tool whose compromise exposed an employee's Google Workspace OAuth grant, then found a few environment variables not marked "sensitive". Two further stories widen the point about identity: Google handing an ICE administrative subpoena's data over without giving the user a chance to challenge it, and major publishers blocking the Internet Archive's crawler. Tidbits and a release round-up (Next.js, Hono, Tokio, Polars, pnpm 11 RC, OpenAI Agents SDK, opencode) close the issue.

## Key takeaways

- OAuth refresh tokens are long-lived credentials: they survive closing the tab, password changes and enabling 2FA until explicitly revoked, so stale "Sign in with Google" grants to SaaS and AI tools are a real attack surface; audit and revoke them regularly (Google account permissions page, and Workspace admin app access controls for teams).
- AI tools that ask for deep OAuth access to hundreds of integrations are a skeleton key if breached; Context.ai's compromised OAuth app affected users across many organisations, and admins were told to check for its client ID.
- Vercel had a "sensitive" flag that auto-encrypts env vars, but the breach used the few variables developers had not flagged: make the safe setting the default, not an opt-in.
- Claude Opus 4.7 follows instructions far more literally, so prompts that relied on the model filling gaps can break; treat prompts more like code that must be correct.
- Hono 4.12.14 includes a security fix for JSX SSR attribute validation (upgrade now); pnpm 11 RC 2 adds `pnpm with` to run any pnpm version and makes `dlx`/`create` respect trust policies; OpenAI Agents SDK 0.14 adds sandboxed agents with Docker/local clients and cloud storage mounts.

## Links

- The issue links the Vercel breach coverage, the Context.ai disclosure, the Google/ICE subpoena story, the Wayback Machine blocking story, an arXiv-search-with-Typesense post, the US OS age-verification proposal, a piece on dev blogs and LLM extraction, Opus 4.7's literal instruction following, Meta's AI Zuckerberg, the Marky markdown viewer and each release's changelog; the email carried only tracking redirects, so open them from the [web version](https://ipenewsletter.substack.com/p/your-google-account-is-now-your-biggest). (not read: fetch limit)

## Packages and tools

- [next](https://www.npmjs.com/package/next) — Next.js 16.2.4: Turbopack fixes and stability patches. · area: web-frameworks
- [@react-three/fiber](https://www.npmjs.com/package/@react-three/fiber) — React Three Fiber 9.6.0: stable shader uniform references, better HMR and React Compiler fit. · area: frontend-ui
- [Tokio](https://github.com/tokio-rs/tokio) — Rust async runtime 1.52.0: io_uring for file AsyncRead, taskdump tracing customisation. · area: runtime
- [hono](https://www.npmjs.com/package/hono) — 4.12.14: JSX SSR attribute-validation security fix, better `app.on` type inference, trailing-slash skip option. · area: web-frameworks
- [Polars](https://github.com/pola-rs/polars) — Python 1.40.0: streaming grouped AsOf join, interpolate and strptime; dataframe interchange protocol deprecated. · area: utilities
- [pnpm](https://www.npmjs.com/package/pnpm) — 11 RC 2: `pnpm with` to run any version, safer `dlx`/`create` defaults. · area: build-tooling
- [OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python) — 0.14.0: SandboxAgent, Manifest, Docker/local sandbox clients, S3/R2/GCS/Azure mounts, snapshots. · area: ai-llm
- [opencode-ai](https://www.npmjs.com/package/opencode-ai) — opencode 1.14.18: native ripgrep backend restored for file search. · area: ai-llm
- [Typesense](https://github.com/typesense/typesense) — Open-source search engine used for a local arXiv paper index. · area: databases-orms

## Worth learning next

- Review your org's Google Workspace third-party app access and set an allow-list for OAuth apps.
- Default every secret in your deploy platform (Vercel, AWS) to encrypted/sensitive and alert on plain-text env vars.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/your-google-account-is-now-your-biggest
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19daf613edb71d06)
