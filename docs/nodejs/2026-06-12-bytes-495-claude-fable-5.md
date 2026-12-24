---
title: "Bytes: Claude Fable 5"
source: "Bytes"
date: 2026-06-12
topic: nodejs
tags: [npm, supply-chain-security, claude, javascript, containers, digest]
link: "https://bytes.dev/archives/495"
gmail_thread: "19ebc80bdc011121"
---

## Summary

Bytes #495 leads with Anthropic's Claude Fable 5, described as a Mythos-class model with safety classifiers that silently hand cybersecurity, bio/chem and distillation prompts to Opus 4.8. Early feedback: it needs less direction and holds context on complex tasks, but it is expensive (about $50 per million tokens, roughly twice Opus) and around 4-5x slower than Opus 4.8. The Cool Bits round-up covers GitHub's plan for npm v12 breaking changes for security, Apple's open-source `container` tool for Macs, files-sdk 1.8, Maizzle for email templates, the Noodle agent orchestrator, TSRX's redesign, Flow pattern matching and Expo calling JSI from Swift. The Spot the Bug segment shows a constructor function called without `new`.

## Key takeaways

- npm v12 is coming with security-driven breaking changes (dependency install scripts off by default and stricter handling of git and remote dependencies, per later coverage), so test CI and installs against the warnings in the latest npm 11 now.
- Fable 5 is a fit for long, hard tasks rather than quick edits: reports put it at about 2x Opus's price and 4-5x slower, despite an 80.3% SWE-Bench-Pro score and one benchmark speedup other models missed.
- Calling an ES5 constructor function without `new` gives no new object: `this` is `undefined` in strict mode (throws) or the global object in sloppy mode, so the result is not the instance you expect. Use `new`, or classes, which throw when called without it.
- Apple's `container` tool runs Linux containers natively on macOS, an alternative to Docker Desktop for local development.

## Links

### The Main Thing

- [Claude Fable 5 and Mythos 5](https://www.anthropic.com/news/claude-fable-5-mythos-5) — Anthropic's launch post for Fable 5, a Mythos-class model released with safety classifiers and an Opus 4.8 fallback for sensitive domains. (not read: fetch limit)
- [Victor Taelin on Fable 5's speedup](https://x.com/VictorTaelin/status/2064448425936994742) — A post reporting Fable found a 1700% speedup for his algorithm that GPT 5.5 and Opus 4.8 missed. (not read: failed)

### Cool Bits

- [JavaScript pattern matching with Flow](https://medium.com/flow-type/javascript-pattern-matching-with-flow-a2a143108897) — George Zahariev on Flow's pattern-matching syntax for JavaScript. (not read: fetch limit)
- [apple/container](https://github.com/apple/container) — Apple's tool for creating and running Linux containers on Mac. (not read: fetch limit)
- [Rethinking TSRX](https://tsrx.dev/blog/rethinking-tsrx) — Dominic Gannaway's redesign of TSRX, dropping implicit returns and moving closer to JSX. (not read: fetch limit)
- [files-sdk](https://github.com/haydenbleasel/files-sdk) — Version 1.8 of a single API to search, watch and operate on remote file systems such as S3 and R2. (not read: fetch limit)
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — GitHub's changelog on npm v12's security-driven breaking changes. (not read: fetch limit)
- [Maizzle](https://maizzle.com/) — A framework for building HTML email templates with Vue and Tailwind CSS. (not read: fetch limit)
- [Noodle](https://poteto.github.io/noodle/) — Lauren Tan's skills-based agent orchestrator that is meant to run itself. (not read: fetch limit)
- [Talking to JSI in Swift](https://expo.dev/blog/talking-to-jsi-in-swift) — Expo explains how it calls React Native's JavaScript Interface directly from Swift. (not read: fetch limit)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — The npm CLI; v12 is planned with security-focused breaking changes · area: build-tooling
- [container](https://github.com/apple/container) — Apple's CLI for running Linux containers on macOS · area: devops-infra
- [files-sdk](https://github.com/haydenbleasel/files-sdk) — One API over remote file systems like S3 and R2; v1.8 released · area: utilities
- [Maizzle](https://maizzle.com/) — Email template framework using Vue and Tailwind · area: frontend-ui
- [Noodle](https://poteto.github.io/noodle/) — Skills-based agent orchestrator · area: ai-llm
- [Flow](https://flow.org/) — Static type checker for JavaScript, now with pattern matching · area: build-tooling
- [TSRX](https://tsrx.dev/) — Component authoring language being redesigned to look more like JSX · area: frontend-ui
- [Expo](https://expo.dev/) — React Native platform, now calling JSI from Swift · area: frontend-ui

## Worth learning next

- Preparing a Node.js monorepo's CI for npm v12 (approved install scripts, git dependencies)
- Running local containers on macOS without Docker Desktop

## Source

- Issue on the web: https://bytes.dev/archives/495
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ebc80bdc011121)
