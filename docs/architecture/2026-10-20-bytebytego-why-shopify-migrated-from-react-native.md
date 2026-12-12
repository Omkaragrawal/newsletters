---
title: "Why Shopify Migrated From React Native"
source: "ByteByteGo"
date: 2026-10-20
topic: architecture
tags: [migration, coding-agents, case-study, testing, architecture-decisions]
link: "https://blog.bytebytego.com/p/why-shopify-migrated-from-react-native"
gmail_thread: "1a159f59539339b2"
---

## Summary

Shopify moved to React Native in 2020 to avoid building every feature twice, to share developers across platforms and to keep iOS and Android in step. By 2025, coding agents had become good enough at porting a feature from one platform to the other that the cost of two native codebases mattered less than React Native's framework maintenance and dependency overhead. Shopify chose a greenfield rewrite in Swift and Kotlin, using the existing app as the reference, and built an internal tool (Helix) to split the migration into small, reviewable checkpoints. The Shop app shipped natively in 12 weeks with faster startup and a smaller Android build.

## Key takeaways

- Architecture trade-offs change as costs change: cheap AI-generated code shifted the cross-platform vs native decision that made sense in 2020.
- Brownfield migration (replace parts gradually) is lower risk but slower; greenfield worked here because the old app was a complete, working specification.
- Asking a model to rebuild a large feature in one go produced code that was hard to maintain and review; small ordered checkpoints, each reviewed before the next, worked better.
- Each checkpoint went through four checks: behavioural tests, visual comparison with the old app, adversarial code review and a final human review.
- Keeping business logic independent of the UI lets it run headlessly through a CLI, so agents can drive actions and inspect state without reading screenshots, which makes verification fast.
- Results: iOS startup dropped from about 3,200 ms to 2,400 ms, Android from about 4,400 ms to 2,200 ms, the Android app shrank from 293 MB to 184 MB, and crash-free sessions went up.

## Links

- [React Native is the Future of Mobile at Shopify](https://shopify.engineering/react-native-future-mobile-shopify) — Shopify's 2020 post announcing that all new mobile apps would be built in React Native, citing productivity, high code sharing between iOS and Android and reuse of web React skills, while keeping existing native apps and native hiring.
- [Helix: The internal tools powering Shopify app's native migration](https://shopify.engineering/helix) — Shopify explains Helix, an internal toolset that keeps LLMs to a strict architecture while porting the React Native app to Swift and Kotlin, breaking each screen into small checkpoints that must pass behaviour tests, a visual review, two adversarial code reviews and engineer approval before the next begins.
- [Migrating Shop app from React Native to native](https://shopify.engineering/shop-app-migration) — Shopify describes rebuilding the Shop app in Swift and Kotlin with AI coding agents, going from proof of concept to the app stores in about 12 weeks, with faster startup on both platforms, a smaller Android build and fewer crashing sessions, and a plan to keep both apps at feature parity.

## Packages and tools

- [React Native](https://reactnative.dev/) — Framework for building iOS and Android apps from one React/TypeScript codebase on top of native UI components; Shopify adopted it in 2020 and moved away from it in 2025-2026. · area: frontend-ui
- [SwiftUI](https://developer.apple.com/xcode/swiftui/) — Apple's declarative UI framework for Swift, the iOS side of the native rewrite. · area: frontend-ui
- [Jetpack Compose](https://developer.android.com/compose) — Android's declarative UI toolkit for Kotlin, the Android side of the native rewrite. · area: frontend-ui

## Worth learning next

- Strangler-fig vs big-bang rewrites for backend services, and how to judge which fits
- Designing headless, testable business logic so agents and tests can drive a Node.js service without a UI

## Source

- Issue on the web: https://blog.bytebytego.com/p/why-shopify-migrated-from-react-native
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a159f59539339b2)
