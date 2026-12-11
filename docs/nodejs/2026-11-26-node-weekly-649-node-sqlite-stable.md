---
title: "node:sqlite marked stable"
source: "Node Weekly"
date: 2026-11-26
topic: nodejs
tags: [nodejs, sqlite, npm-security, fastify, aws-lambda, coding-agents]
link: "https://nodeweekly.com/issues/649"
---

## Summary

Node Weekly #649 leads with the built-in `node:sqlite` module being marked stable in the latest Node 27 alpha, plus a look at how frameworks that vendor dependencies can hide vulnerabilities from `npm audit`. Other items: AWS Lambda support for Node.js 26, critical security fixes in several Fastify plugins, a proposal for a built-in pprof CPU profiler, and two pieces on making codebases work better with coding agents.

## Key takeaways

- `node:sqlite` is stable as of the Node 27 alpha, more than two years after its experimental debut; no native addon needed.
- `npm audit` can report zero issues for an app whose framework vendors (bundles) its dependencies; audit the bundled packages separately.
- Fastify plugins had critical fixes: middleware bypasses in @fastify/express and @fastify/middie, and request smuggling in @fastify/reply-from; update if you use them.
- AWS Lambda now offers Node.js 26 as a managed runtime and container base image.
- An open Node PR proposes a built-in pprof CPU profiler ported from Datadog's work; Node's main branch moved to the faster Ada 4.1 URL parser.
- Making a monorepo agent-friendly (feature folders, strict lint rules, more tests) surfaced long-standing bugs; a benchmark study found agents solved JavaScript issues at least as often as TypeScript ones.
- Also noted: a production memory-leak hunt in a NestJS app, refactoring a Fastify app for testability, ioredis 6.1 and Awilix 14.0 releases.

## Worth learning next

- Using `node:sqlite` for local caches, tests and small services instead of better-sqlite3.
- Auditing vendored and transitive dependencies (npm audit, osv-scanner, SBOMs) in Node.js CI.
- Planning the Lambda runtime upgrade path to Node.js 26.
