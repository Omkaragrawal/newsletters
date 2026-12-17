---
title: "One dev, a new language, three months: the story of Exact"
source: "The Pragmatic Engineer"
date: 2026-12-15
topic: llm-usage
tags: [coding-agents, compilers, case-study, ai-assisted-development, documentation]
link: "https://newsletter.pragmaticengineer.com/p/exact-deepdive"
gmail_thread: "1a27accdb028f97e"
---

## Summary

A deep dive on Exact, an open-source cross-platform UI framework and new language (Contract) built mostly solo in about three months by Expo's co-founder Charlie Cheever with coding agents. It covers why a new language for agents can work despite missing training data, the "Linked Literate Programming" setup of about 2,000 cross-linked markdown docs that act as the real source, a fleet of 19 machines and real devices that agents SSH into to build and verify on six platforms, and benchmarks claiming SwiftUI-beating, UIKit-level performance. The architecture walkthrough after the first part is for paid subscribers.

## Key takeaways

- Treat specs as the source code: Exact's ~2,000 linked markdown files (research notes, RFCs, specs, explainers, plans, principles) are what agents read and rebuild from, which is why full mid-project rewrites took weeks, and the author prefers well-described issues over PRs.
- A new language is viable for agents if its compiler errors are excellent, because agents learn the language by trial and error from those messages.
- Link code to docs and docs to each other so agents discover only the documentation they need instead of loading everything into context.
- Let agents load-balance a machine fleet: one shared file lists machines, strengths and capabilities over Tailscale, and agents SSH to the right OS or an idle box for benchmarks.
- Use separate roles: strong models orchestrate and split work, a coding model writes, and two "pedantic reviewers" from different models check foundational code; about 180 commits a day in November, 75% from one person.
- Contract knows UI, state and actions at compile time, so the runtime skips React Native-style tree diffing and only applies the changes it already knows about.
- Agents weaken the old reasons for cross-platform frameworks (consistency and team size), which is why some companies such as Shopify are moving back to native.

## Links

- [From Swift to Mojo and high-performance AI engineering (Chris Lattner)](https://newsletter.pragmaticengineer.com/p/from-swift-to-mojo-and-high-performance) — Earlier conversation where Lattner argued new languages should optimise for readability, not for LLMs. (not read: from issue text)
- [What is happening with code reviews](https://newsletter.pragmaticengineer.com/p/what-is-happening-with-code-reviews) — On human code review becoming less common as agents generate more code. (not read: from issue text)
- [Expo](https://expo.dev/) — The React Native framework and company behind Exact. (not read: from issue text)
- [Cross-platform mobile development with Expo](https://newsletter.pragmaticengineer.com/p/expo) — Earlier deep dive on Expo's role in the React Native stack. (not read: from issue text)
- [Exact (GitHub)](https://github.com/expo/exact) — The open-source Exact repository, pre-alpha and working on web and iOS. (not read: from issue text)
- [Exact 3 (GitHub)](https://github.com/expo/exact3) — The December rewrite of Exact's core, including a JavaScript engine to replace Hermes. (not read: from issue text)
- [Linked Literate Programming (GitHub)](https://github.com/ccheever/llp) — The author's framework of linked markdown docs for agent-driven development. (not read: from issue text)
- [Literate programming (Wikipedia)](https://en.wikipedia.org/wiki/Literate_programming) — Knuth's 1980s idea of organising code for human understanding. (not read: from issue text)
- [Request for Comments (Wikipedia)](https://en.wikipedia.org/wiki/Request_for_Comments) — Background on the RFC document format. (not read: from issue text)
- [LLP 1197: the Windows host in Exact 3 (RFC)](https://github.com/expo/exact3/blob/main/llp/1197-the-windows-host-in-exact3.rfc.md) — Example RFC on Windows issues found from user reports, with decisions referenced from code. (not read: from issue text)
- [LLP 1197.000: what Windows bugs and code show (research note)](https://github.com/expo/exact3/blob/main/llp/1197.000-what-windows-bugs-and-code-show.research.md) — Example research note feeding that RFC. (not read: from issue text)
- [LLP 1186.000: CSS layout specification (spec)](https://github.com/expo/exact3/blob/c17aa213f/llp/1186.000-css-layout-specification.spec.md) — Example spec agents must follow. (not read: from issue text)
- [LLP 0000: Exact 3 explainer](https://github.com/expo/exact3/blob/c17aa213f/llp/0000-exact3.explainer.md) — The root explainer document. (not read: from issue text)
- [LLP 1177: Exact 3 RFC (plan)](https://github.com/expo/exact3/blob/c17aa213f/llp/1177-exact3.rfc.md) — Linked as the example plan. (not read: from issue text)
- [LLP 1206: Exact 3 values (principle)](https://github.com/expo/exact3/blob/c17aa213f/llp/1206-exact3-values.principle.md) — Example cross-cutting principles doc. (not read: from issue text)
- [RFCs and design docs](https://newsletter.pragmaticengineer.com/p/rfcs-and-design-docs) — Earlier piece on how high-performing teams used RFC and planning docs before AI. (not read: from issue text)
- [Cross-platform mobile development](https://newsletter.pragmaticengineer.com/p/cross-platform-mobile-development) — Earlier coverage of cross-platform framework trade-offs. (not read: from issue text)
- [Shopify goes native on mobile](https://newsletter.pragmaticengineer.com/p/shopify-native-mobile) — Why Shopify moved back from React Native to native, since AI writes native code well. (not read: from issue text)
- [Contract for humans (Exact docs)](https://exact.expo.dev/docs/learn/contract-for-humans) — Introduction to the Contract language that describes UI, state and data flow. (not read: from issue text)

## Packages and tools

- [Exact](https://github.com/expo/exact) — Agent-friendly cross-platform UI framework targeting web, iOS, Android, Windows, Mac and Linux · area: frontend-ui
- [Hermes](https://github.com/meta/hermes) — Meta's JavaScript engine for React Native, which Exact 3 replaces with its own · area: runtime
- [Tailscale](https://tailscale.com/) — Mesh VPN linking the build and test fleet · area: devops-infra
- [Rex](https://www.superlogical.com/rex) — Multi-session terminal the author now uses for agent sessions · area: cli-terminal
- [cmux](https://cmux.com/) — Terminal multiplexer for agent sessions, used before Rex · area: cli-terminal
- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer · area: cli-terminal
- [T3Code](https://t3.codes/) — Agent coding tool the author is experimenting with · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — One of the coding harnesses in the setup · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, used for writing and reviewing code · area: ai-llm

## Worth learning next

- Writing agent-readable specs and RFCs for a backend service
- Running coding agents across remote machines over SSH safely
- Compile-time reactivity (Svelte, Solid) versus virtual DOM diffing

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/exact-deepdive
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27accdb028f97e)
