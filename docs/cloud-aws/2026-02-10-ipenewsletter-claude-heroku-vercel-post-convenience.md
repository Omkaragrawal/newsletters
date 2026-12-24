---
title: "Claude, Heroku, and Vercel Mark the Post-Convenience Era"
source: "Last Week in Plain English"
date: 2026-02-10
topic: cloud-aws
tags: [paas, heroku, ai-coding-agents, multi-agent, release-notes]
link: "https://ipenewsletter.substack.com/p/claude-heroku-and-vercel-mark-the"
gmail_thread: "19c46e3851106d1d"
---

## Summary

Issue #240 ties three stories into one argument: platforms that only sell convenience are being squeezed, while the winners either give AI output a way to be verified and shipped or compound value through data and network effects. The stories are Anthropic's 16-agent C compiler experiment, Heroku moving to a sustaining-engineering model (no new features), and Vercel rebuilding v0 to work inside real repos and deploy through normal Git and CI. Tidbits and a release round-up follow: ESLint 10, Bun 1.3.9, Claude Code 2.1.33 with agent memory and teams, Polars 1.38, tRPC 11.10 and more. The web post is paywalled; this note is from the full email.

## Key takeaways

- The compiler experiment worked because of scaffolding, not raw intelligence: GCC as a known-good oracle, the test suite and CI as the reward signal, task locks to keep 16 agents from fixing the same bug, and humans adjusting the environment when agents optimised the wrong thing. Result: ~100k lines of Rust, ~2,000 sessions, ~$20k, able to build Linux 6.9 on x86, ARM and RISC-V, but with worse output than GCC at -O0 and frequent regressions when pushed further.
- Lesson for using agents on big jobs: pick problems with an oracle and a large automated test suite, and give agents a coordination mechanism (locks or partitioned work) or they collide.
- Heroku is effectively in maintenance: stability, security and support only, existing customers unchanged, new enterprise contracts limited. If you are choosing a platform for the next 5-10 years, plan to move off it (containers, Vercel/Render/Railway, Lambda or Cloud Run cover the same ground).
- The new v0 imports a real GitHub repo into a sandbox with the project's env vars, opens branches and PRs from a Git panel, deploys on merge and connects to Snowflake and AWS with access controls. The point: AI made writing code cheap, so the value moves to verifying and shipping it safely.
- ESLint 10 drops `.eslintrc` completely and needs Node `^20.19 || ^22.13 || >=24`; read the migration guide first.
- Bun 1.3.9 adds `bun run --parallel` / `--sequential` across workspaces plus many Node compatibility and performance fixes; Claude Code 2.1.33 adds persistent agent memory (user, project, local scope), agent lifecycle hooks and early agent teams.

## Links

### Headlines

- [Building a C compiler with a team of parallel Claudes (Anthropic)](https://www.anthropic.com/engineering/building-c-compiler) — 16 agents looped autonomously in containers, coordinating through git and lock files, with heavy investment in tests built for a model; after ~2,000 sessions and ~$20k they produced a ~100k-line Rust C compiler that builds Linux 6.9 on three architectures, but it still calls GCC for 16-bit boot code, has no assembler or linker of its own, and emits slower code than unoptimised GCC.
- [An update on Heroku](https://www.heroku.com/blog/an-update-on-heroku/) — Heroku says nothing changes for existing enterprise or card-paying customers (pricing, billing, service and renewals stay the same), while new enterprise contracts are now limited to specific cases.
- [Introducing the new v0 (Vercel)](https://vercel.com/blog/introducing-the-new-v0) — v0 rebuilt to work on existing repos in a sandbox with real config, with a Git panel for branches and PRs, deploy on merge, Snowflake and AWS integrations and deployment protection. (not read: fetch limit)

### Open source spotlight

- [OpenMessage](https://github.com/MaxGhenis/openmessage) — Local-first Google Messages client (Apache 2.0) with a local web UI and an MCP server exposing seven tools to read and send SMS/RCS from Claude Code; messages are kept in SQLite on your machine. (not read: fetch limit)

### Latest releases

- [Bun v1.3.9](https://bun.sh/blog/bun-v1.3.9) — Parallel and sequential script running across workspaces, Node compatibility fixes, SIMD-accelerated regex, JIT speed-ups for common string and collection calls, ARM64 crash fixes and better NO_PROXY handling. (not read: fetch limit)
- [ESLint v10.0.0 released](https://eslint.org/blog/2026/02/eslint-v10.0.0-released/) — Major release that removes eslintrc support and long-deprecated APIs, tightens RuleTester and raises the minimum Node version. (not read: fetch limit)

## Packages and tools

- [eslint](https://www.npmjs.com/package/eslint) — Linter; v10 removes `.eslintrc`, drops deprecated APIs and requires Node ^20.19, ^22.13 or >=24 · area: build-tooling
- [bun](https://bun.sh/blog/bun-v1.3.9) — JS runtime; 1.3.9 adds `bun run --parallel`/`--sequential`, Node compat and perf fixes · area: runtime
- [@trpc/server](https://www.npmjs.com/package/@trpc/server) — End-to-end typesafe APIs; 11.10 adds origin errors in `cause`, respects encoders in connectionParams and exposes `batchIndex` for batched requests · area: web-frameworks
- [esbuild](https://www.npmjs.com/package/esbuild) — Bundler; 0.27.3 keeps URL fragments in data URLs (e.g. `clip-path: url(...#id)`) · area: build-tooling
- [next](https://www.npmjs.com/package/next) — React framework; 15.5.12 is a small backport release · area: frontend-ui
- [Polars](https://github.com/pola-rs/polars) — DataFrame library; 1.38 brings big streaming-engine gains, zero-copy uploads to object storage and many fixes · area: databases-orms
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent; 2.1.33 adds persistent agent memory, lifecycle hooks, sub-agent spawn controls and early agent teams · area: ai-llm
- [v0](https://v0.app) — Vercel's AI app builder, now working on real repos with Git-based deploys · area: frontend-ui
- [Heroku](https://www.heroku.com) — PaaS now in sustaining-engineering mode · area: devops-infra
- [Buildkite](https://buildkite.com) — CI platform where you own the compute, pitched in the issue as the alternative to GitHub Actions · area: devops-infra
- [DuckDB](https://duckdb.org) — Embedded analytics database used in a self-hosted Google Trends-style CLI from the tidbits · area: databases-orms
- [OpenMessage](https://github.com/MaxGhenis/openmessage) — Local Google Messages client with an MCP server · area: ai-llm

## Worth learning next

- Plan the ESLint 10 migration for your Node.js repos: move to flat config and check the Node version floor in CI.
- If any service still runs on Heroku, sketch its move to containers on ECS/Fargate or a serverless option and estimate the cost.
- Read the compiler post's harness section and apply its ideas (oracle tests, lock files, small tasks) to an agent-driven refactor.

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/claude-heroku-and-vercel-mark-the
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c46e3851106d1d)
