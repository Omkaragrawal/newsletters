---
title: "A month with JavaScript off by default (JavaScript Weekly #813)"
source: "JavaScript Weekly"
date: 2026-12-02
topic: nodejs
tags: [javascript, node-releases, npm, supply-chain, aws-lambda, tooling]
link: "https://javascriptweekly.com/issues/813"
---

## Summary

Weekly JavaScript digest. For a Node.js backend engineer, the most relevant items are Node.js LTS releases (v26.14 and v24.23), AWS Lambda adding a managed Node.js 26 runtime, npm batch approval for staged package releases, and a reminder that `npm audit` can miss vendored dependencies. It also covers a benchmark of JS table libraries up to 500K rows, Vite 8.4's dev-server file allow-list, Vercel's Eve 1.0 agent framework, and an experiment finding that TypeScript did not help coding agents solve more issues than plain JavaScript.

## Key takeaways

- Node.js v26.14.0 LTS adds `fs.mkstemp()`, `subprocess.timedOut`, and mock and promise helpers for the built-in test runner; v24.23.0 LTS also shipped.
- AWS Lambda now offers Node.js 26 as a managed runtime, bringing the Temporal API to serverless functions.
- npm can now batch-approve several staged package releases with one 2FA approval, which helps maintainers of related packages.
- `npm audit` can report zero vulnerabilities on apps that vendor dependencies, because vendored code is not inspected, so do not treat a clean audit as complete supply-chain coverage.
- Vite 8.4 adds an opt-in allow-list for files the dev server may serve, planned as the default in the next major; a reported checkout skimmer exfiltrated card data over WebRTC data channels.
- An Evil Martians benchmark found coding agents solved JavaScript issues about as well as TypeScript ones, with type errors costing under 1% of agent time.

## Worth learning next

- The Node.js built-in test runner's mocking APIs as a replacement for Jest in backend services.
- Supply-chain hardening for Node services: lockfile auditing, vendored code scanning and staged npm publishing.
