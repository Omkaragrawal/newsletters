---
title: "Why has Shopify dropped React Native?"
source: "The Pragmatic Engineer"
date: 2026-09-29
topic: engineering-career
tags: [react-native, mobile, ai-coding, architecture-decisions, kotlin-multiplatform]
link: "https://newsletter.pragmaticengineer.com/p/shopify-native-mobile"
gmail_thread: "1a0ede886e0a6800"
---

## Summary

A deep dive on Shopify moving its mobile apps from React Native back to native Swift and Kotlin, a year after praising RN. In 2020 RN solved slow Android launches, duplicated features and feature parity, and Shopify got fast, stable apps. Now coding agents handle enough of the implementation, porting and review that building twice no longer costs what it did, while native keeps fewer layers between code and platform. The Shop app was rewritten natively in 12 weeks, and a shared headless test suite validates the same business logic in both languages. The email is a partial preview (free preview only); later sections on Airbnb, Notion and Kotlin Multiplatform are cut off.

## Key takeaways

- Re-check old trade-offs when costs shift: "write once" mattered because writing twice was expensive; agents changed that cost, not the benefits of native.
- When maintaining parallel implementations, a single shared test suite that both must pass (run headless for fast agent feedback) keeps them from drifting.
- RN's New Architecture gave Shopify only modest startup gains (about 10% Android, 3% iOS); fewer abstraction layers leave more room to optimise.
- One engineer owning a feature across both platforms keeps context in one place; LLMs make cross-platform contribution easier.
- Rebuilds should be held to the same performance, stability and accessibility bar, and designed so both humans and agents can understand and test them.

## Links

- [Why has Shopify dropped React Native?](https://newsletter.pragmaticengineer.com/p/shopify-native-mobile) — the full article; links to Shopify's announcements and RN architecture docs were tracking redirects that could not be resolved.

## Packages and tools

- [React Native](https://reactnative.dev/) — Cross-platform mobile framework Shopify is moving away from. · area: frontend-ui
- [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html) — Shares Kotlin business logic across iOS and Android while UI stays native. · area: frontend-ui

## Worth learning next

- Writing architecture decision records that state the cost assumptions behind a choice.
- Contract or golden tests shared across multiple implementations.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/shopify-native-mobile
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ede886e0a6800)
