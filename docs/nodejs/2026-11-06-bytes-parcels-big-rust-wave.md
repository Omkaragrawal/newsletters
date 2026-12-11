---
title: "Bytes: Parcel's Big Rust Wave"
source: "Bytes"
date: 2026-11-06
topic: nodejs
tags: [javascript-ecosystem, rust, build-caching, security-releases, bytes]
link: "https://bytes.dev/archives/536"
---

## Summary

Issue #536 leads with the Parcel 3 alpha, a ground-up Rust rewrite of the bundler with no dependency on Node at all: CLI, dev server, transformers, bundler and optimisers ship as one binary under 30 MB. The team cites Node's inability to share memory across threads and AI being good at writing tedious Rust as the reasons. The rest of the issue flags Node.js security releases for the 22, 24 and 26 lines, a GitHub Actions hardening guide, Remix v3.2 with CSP support and Chrome's HTML-in-Canvas API.

## Key takeaways

- Parcel 3 claims up to 100x faster cold builds (React Spectrum docs went from 87.6 s to 810 ms) and 2.5x-6.6x less memory; install size drops from about 120 MB plus hundreds of npm deps to a single <30 MB binary.
- It removes the disk cache: when builds are fast enough, cache invalidation becomes the bottleneck and a source of bugs, so it keeps only in-memory incremental rebuilds.
- Plugins use a stable C interface (Rust, Go, Swift), with simple JS/TS plugins running in an embedded QuickJS runtime.
- The JS tooling trend continues: core tools move to native code (Rust), and Node becomes the host for configuration rather than the engine.
- Node.js announced HIGH-severity security releases for v22, v24 and v26 (details embargoed until 11 November); plan to patch runtimes promptly.
- Remix v3.2 adds Content Security Policy support; Socket published guidance on hardening GitHub Actions against outside threats.
- Spot the bug: a queue's `peek()` must return the first item (`list[0]`), not the last, for FIFO semantics.

## Worth learning next

- Hardening GitHub Actions workflows for a Node.js service (pinned action SHAs, least-privilege tokens).
- Automating Node.js runtime patch upgrades in Docker base images.
