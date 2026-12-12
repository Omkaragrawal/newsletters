---
title: "How Anthropic Migrated Its API to Rust Without Downtime"
source: "Hungry Minds"
date: 2026-11-30
topic: architecture
tags: [migration, shadow-traffic, rust, zero-downtime, digest]
link: "https://hungrymindsdev.substack.com/p/how-anthropic-migrated-its-api-to"
gmail_thread: "1a22d4c167f489a1"
---

## Summary

Weekly engineering digest led by Anthropic's migration of its Messages API from Python to Rust. Instead of trusting a ported test suite, the team shadowed real traffic through both paths and compared checkpoints. Other items cover zero-downtime DB migration with a routing pin (LinkedIn), a quadratic webhook handler that saturated an autoscaler (Sentry), AWS Lambda's 30-minute timeout and a fetch timeout tip.

## Key takeaways

- A ported test suite can pass while both code and assertions changed together; Anthropic found 100+ weakened assertions across about 700 integration tests.
- Shadow traffic: run requests through old and new paths, compare checkpoints before and after the model call, call the model once and replay its output to the new path, and avoid double-counting billing and rate limits.
- Record the shape and location of differences, not customer content; agents reproduced discrepancies in sandboxes and engineers reviewed fixes. Result: about 70% less CPU per request in one region and about 20% lower median time to first token.
- LinkedIn's "database pin" is a self-expiring routing pin that keeps read-after-write consistency while cutting live data over from Oracle to MySQL.
- Sentry traced a pegged autoscaler to a webhook handler doing quadratic cross-service lookups, potentially millions of RPC calls per event.
- AWS Lambda on-demand max timeout went from 15 to 30 minutes (longer runs hold concurrency longer). Node tip: use `AbortSignal.timeout()` on `fetch` and check `response.ok`, because fetch does not reject on 4xx/5xx.

## Links

### Software engineering articles

- [Migrating our Messages API to Rust](https://anthropic.com/research/migrating-api-to-rust) — Anthropic used the live Python service as the oracle: it shadowed production traffic through both versions, replayed a single model output to the Rust path, compared each pipeline stage, and logged only the position and size of differences; agent loops fixed mismatches under human review, giving about 70% less CPU per request and about 20% lower median time to first token.
- [The beauty of CSS mixins](https://patrickbrosset.com/articles/2026-11-25-the-beauty-of-css-mixins) — Patrick Brosset walks through the experimental `@mixin` and `@apply` CSS syntax (behind a Chromium flag) for reusing declaration blocks with parameters, nested rules and private variables, with named breakpoints and a theming demo.
- [The Database Pin: Zero-Downtime Database Migrations with Strong Read-After-Write Consistency](https://linkedin.com/blog/engineering/infrastructure/the-database-pin-zero-downtime-database-migrations-with-strong-read-after-write-consistency) — LinkedIn describes a self-expiring routing pin that keeps a user's reads on the database they last wrote to while live financial data moves from Oracle to MySQL, so cutover keeps read-after-write consistency. (not read: failed)
- [Replaying merged changes: how we test whether a knowledge base makes coding agents better](https://engineering.grab.com/replaying-merged-changes-knowledge-base-coding-agents-better) — Grab replayed 50 recently merged changes, using each real diff as the answer key, and found every one of five agent stacks planned better with its service knowledge base, mostly thanks to code-derived flow documents and impact maps.
- [Type errors cost our coding agents under 1% of their time](https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time) — Evil Martians found no measurable solve-rate gain from static typing across public benchmarks and their own Ruby and Rust runs; adding Sorbet or RBS to a Rails app did not help, and time spent reading code and running tests mattered far more.
- [How one quadratic webhook handler pinned our autoscaler at its ceiling](https://blog.sentry.io/quadratic-webhook-autoscaler-ceiling) — Sentry's RPC autoscaler sat at 256 pods because three GitLab integration bugs combined: an old grouping bug merged 2,000+ installations into one record, a fix enabled webhooks for all of them, and an N-squared lookup made millions of RPC calls per webhook; patching it cut average pods from about 150 to 42.
- [Deterministic Simulation Testing](https://martinfowler.com/articles/deterministic-simulation-testing.html) — Unmesh Joshi's explainer on making distributed-system bugs reproducible by swapping clocks, networks and storage for seeded, tick-driven simulations on one thread (also in the previous issue).

### More articles

- [Your Tools are Hiding npm Audits from You](https://zachleat.com/web/npm-audit-report) — Zach Leatherman shows that frameworks like Next.js and Vite bundle their own dependencies, so those packages never appear in `npm audit`, and that many scaffolding CLIs and package managers hide audit output, which weakens supply-chain visibility.
- [Abolish Lock Poisoning](https://lucumr.pocoo.org/2026/11/25/poisoning) — Armin Ronacher argues Rust's mutex poisoning causes more outages and deadlocks than it prevents and should become an explicit opt-in wrapper rather than the default.
- [Safe, automated bug discovery and fixing with Prospero](https://nullprogram.com/blog/2026/11/27) — Chris Wellons runs the Prospero agent harness inside a network-less Docker or Podman container to run unattended fuzzing campaigns with libFuzzer or AFL++ under sanitizers, keeping agent mistakes contained while fixes are committed out.
- [How I Rebuilt Eleventy in Rust with AI in One Week](https://joshtronic.com/2026/11/22/eleventy-rebuilt-rust) — Josh Sherman used AI agents to port Eleventy to Rust in about a week, getting byte-identical output for his site at roughly $2,250 of API-equivalent cost, while still needing human judgment for trade-offs and edge cases.
- [If you want failover to work, use it often](https://bencane.com/posts/2026-11-25-failover-often) — Benjamin Cane argues that idle standby paths decay, so teams should fail over routinely, for example during releases, to surface stale dependencies and capacity gaps while they are in control.
- [Building a mechanical watch in a database](https://www.sqlartist.com/posts/the-watchmaker-building-a-mechanical-watch-in-a-database/) — A 26 mm watch movement modelled entirely as SQL geometry, started in SQL Server 2025 for 2D parts and moved to PostgreSQL with PostGIS for 3D, with every animation frame computed in SQL.
- [Crushing JIRA tickets is a party trick, not a path to impact](https://seangoedecke.com/party-tricks) — Sean Goedecke argues that closing tickets fast does not earn promotions; impact comes from shipping projects tied to leadership priorities, so engineers should keep checking what matters most and drop low-value work.
- [MCP Gateway: How Snap Checks Both the Person and the Agent](https://eng.snap.com/mcp-gateway) — Snap routes employee agents to 1,100+ internal tools through one gateway that gives agents their own read-only-by-default identities, carries the original requester in attestation tokens, and authorises each call against both the person and the agent.

### Tech and AI trends

- [Introducing Search for Agents](https://blog.cloudflare.com/search-for-agents) — A single toggle or API call makes Cloudflare index a site into an AI Search instance, advertise the endpoint on each page and return Markdown results, so agents can search instead of crawling.
- [AWS Lambda Doubles Its Timeout to 30 Minutes after Eight Years at 15](https://infoq.com/news/2026/11/aws-lambda-30-minute-timeout) — On-demand Lambda Event Functions can now run 30 minutes in all commercial regions without opt-in; longer runs double concurrency at the same request rate, need longer SQS visibility timeouts and require recreating Kafka mappings.
- [Researchers plant 2m canaries into the AI supply chain. A privacy disaster surfaced](https://arstechnica.com/security/2026/11/a-leaky-ai-supply-chain-is-exposing-secret-user-data-at-an-alarming-rate) — Ars Technica reports on a study that seeded prompts with millions of trackable secrets and found AI providers and resellers leaking or harvesting them, sometimes against their own privacy policies.
- [Introducing Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) — Anthropic's beta bundles Code Review with two new agents, PR Steward and Claude Approvals, to review, fix and policy-approve pull requests on GitHub for Team and Enterprise plans.
- [Is Jevons Paradox holding?](https://openrouter.ai/blog/insights/is-jevons-paradox-holding) — OpenRouter data shows tokens up 44x in 2026 but spend only 7.6x, with price elasticity falling from about 5.5 to 1.2, which may be a lull between model launches.
- [GPT 6.2 Astra Solves a Historical Mystery](https://simonwillison.net/2026/Nov/24/astra-historical-mystery) — Simon Willison links a historian's case study where GPT-6.2 Astra identified the creator of an anonymous 1808 sketchbook by finding an overlooked archival source.

## Packages and tools

- [Rust](https://www.rust-lang.org) — Systems language Anthropic moved its Messages API to; also the subject of the lock-poisoning debate and the Eleventy port. · area: runtime
- [Bun](https://bun.sh) — JavaScript runtime whose Zig-to-Rust port Anthropic cites as precedent. · area: runtime
- [MySQL](https://www.mysql.com) — Target database of LinkedIn's Oracle migration. · area: databases-orms
- [Sorbet](https://sorbet.org) — Ruby type checker tested by Evil Martians; it did not raise agent solve rates. · area: testing
- [RBS](https://github.com/ruby/rbs) — Ruby type signature language, also tested with no measurable gain for agents. · area: testing
- [typescript](https://www.npmjs.com/package/typescript) — Did not beat plain JavaScript for agents once mislabelled benchmark tasks were fixed. · area: build-tooling
- [next](https://www.npmjs.com/package/next) — Next.js bundles its own dependencies, which hides them from npm audit. · area: web-frameworks
- [vite](https://www.npmjs.com/package/vite) — Build tool that also bundles dependencies out of npm audit's view. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager whose `npm audit` report can be hidden or incomplete. · area: security
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager named among tools that hide audit output. · area: build-tooling
- [Prospero](https://nullprogram.com/blog/2026/11/27) — AI coding harness used to run unattended fuzzing and fixes inside a container. · area: ai-llm
- [Podman](https://podman.io) — Daemonless container engine used to sandbox the fuzzing agent without network access. · area: devops-infra
- [AFL++](https://github.com/AFLplusplus/AFLplusplus) — Coverage-guided fuzzer used in the Prospero campaigns. · area: testing
- [libFuzzer](https://llvm.org/docs/LibFuzzer.html) — In-process LLVM fuzzing engine used with sanitizers. · area: testing
- [@11ty/eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator that was ported to Rust with AI agents. · area: build-tooling
- [PostGIS](https://postgis.net) — Spatial extension for PostgreSQL that made the 3D watch build possible. · area: databases-orms
- [Cloudflare AI Search](https://developers.cloudflare.com/ai-search/) — Managed search index behind Cloudflare's new Search for Agents toggle. · area: ai-llm
- [AWS Lambda](https://aws.amazon.com/lambda/) — On-demand Event Functions now allow a 30-minute maximum timeout. · area: devops-infra
- [Claude Ship](https://claude.com/resources/articles/introducing-claude-ship) — Beta product combining Claude Code Review with fix and approval agents for GitHub PRs. · area: ai-llm
- [OpenRouter](https://openrouter.ai) — LLM routing API whose usage data shows tokens growing much faster than spend. · area: ai-llm

## Worth learning next

- Shadow/dark-launch traffic comparison for rewriting a Node.js service, including side-effect suppression.
- Read-after-write consistency strategies during database cutovers (dual writes, routing pins, CDC).

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-anthropic-migrated-its-api-to
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22d4c167f489a1)
