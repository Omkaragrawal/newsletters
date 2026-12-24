---
title: "The programming language after Kotlin – with the creator of Kotlin"
source: "The Pragmatic Engineer"
date: 2026-02-13
topic: backend-apis
tags: [programming-languages, java, podcast, ai-coding, developer-tools]
link: "https://newsletter.pragmaticengineer.com/p/the-programming-language-after-kotlin"
gmail_thread: "19c538066b2fdf53"
---

## Summary

A podcast episode with Andrey Breslav, who led Kotlin's design at JetBrains and now builds CodeSpeak. He explains why Kotlin was started (Java's language had barely moved between 2004 and 2014 while C# kept adding features), how the early team and tooling were built, which design choices he would keep or change, and why two-way Java interoperability made adoption possible. The second half turns to LLM-era development: CodeSpeak as a structured-English layer that keeps engineers in charge of intent, the expected return of the IDE for agent-first workflows, and the claim that using AI coding tools well is a learnable skill.

## Key takeaways

- A new language wins by fitting into the existing ecosystem: Kotlin's bet was seamless two-way Java interop, so teams could adopt it file by file instead of rewriting.
- Ship the tooling before the compiler: the first Kotlin "release" was an IntelliJ plugin built on the IDE's parser, enough to demo and get feedback on syntax before anything compiled.
- Small syntax decisions are permanent: dropping the ternary operator (because `if` was already an expression and `?`/`:` were wanted for nullability and types) is Breslav's biggest regret, and it can't be retrofitted.
- Smart casts (after `if (x is String)`, `x` is treated as a String) remove a lot of cast noise but need a non-trivial flow-analysis algorithm in the compiler; the idea came from the little-known Gosu language.
- A stricter consumer is a good test bed: Android's toolchain rejected bytecode the JVM tolerated, which pushed Kotlin to emit spec-correct bytecode and later led to Google's official support in 2017.
- Prompting and steering coding agents is a skill with a real spread between people; ignore extreme social-media claims, but invest in learning it.

## Links

- [Episode on YouTube](https://youtu.be/ZggUn2mNqMU) — Full video of the conversation with Andrey Breslav. (not read: failed)
- [Kotlin smart casts explained (Medium)](https://medium.com/@arshamjafari85/title-kotlins-smart-casts-unveiling-the-magic-of-type-inference-6a323fbde3a8) — Short explainer: once a null check or `is` test passes, the compiler lets you use the value as the narrower type without an explicit cast, which improves readability and reduces null errors; it doesn't discuss the limits.
- [CodeSpeak](https://www.codespeak.dev/) — Describes itself as an agentic engineering toolkit for writing software in structured natural language: it captures intent from agent chats, turns it into requirements mapped to code, lets you review each change against them and feeds the relevant requirements back into agent context.
- [Google I/O 2017: Empowering developers to build the best experiences across platforms](https://android-developers.googleblog.com/2017/05/google-io-2017-empowering-developers-to.html) — Google's announcement that Android officially supports Kotlin alongside Java and C++, calling it mature and production-ready.
- [Creating The Best Programming Language: The Story of Kotlin (documentary)](https://www.youtube.com/watch?v=uE-1oF9PyiY) — Documentary on how Kotlin was created at JetBrains. (not read: failed)
- [Shoulders of Giants: Languages Kotlin Learned From (Kotlin Dev Day 2022)](https://www.youtube.com/watch?v=7z_K-hTTeqI) — Breslav's talk on the features Kotlin borrowed from Java, C#, Scala, Groovy, Gosu and others. (not read: failed)
- [Gosu (Wikipedia)](https://en.wikipedia.org/wiki/Gosu_(programming_language)) — JVM language from Guidewire, cited as the source of Kotlin's smart-cast idea. (not read: fetch limit)
- [Ceylon (Wikipedia)](https://en.wikipedia.org/wiki/Ceylon_(programming_language)) — Red Hat's JVM language from the same era, mentioned as a contemporary of Kotlin. (not read: fetch limit)
- [Tony Hoare (Wikipedia)](https://en.wikipedia.org/wiki/Tony_Hoare) — Inventor of the null reference, which he called his "billion-dollar mistake"; came up in the null-safety discussion. (not read: fetch limit)
- [Ross Tate's website](https://rosstate.org) — Programming-language researcher mentioned in the episode in connection with Kotlin's type system. (not read: fetch limit)
- [Borland (Wikipedia)](https://en.wikipedia.org/wiki/Borland) — Maker of Turbo Pascal and Delphi, mentioned in the language-history part of the conversation. (not read: fetch limit)

### Related Pragmatic Engineer deep dives

- [Cross-platform mobile development](https://newsletter.pragmaticengineer.com/p/cross-platform-mobile-development) — Compares React Native, Flutter, native-first and web-based options (Cordova, Ionic) with adoption data and company case studies. (not read: paywall)
- [From Swift to Mojo and high-performance AI engineering with Chris Lattner](https://newsletter.pragmaticengineer.com/p/from-swift-to-mojo-and-high-performance) — Interview with the creator of LLVM, Swift and Mojo on language and compiler design, his work at Google, Tesla and SiFive, and Mojo as a fast, Python-compatible language for AI.
- [Building Reddit's iOS and Android app](https://newsletter.pragmaticengineer.com/p/building-reddits-ios-and-android) — Reddit's mobile platform engineers on the rebuild from 2021: a new core stack, MVP to MVVM, better testing, REST to GraphQL, and choices around Jetpack Compose, SwiftUI and server-driven UI.
- [Notion: going native on iOS and Android](https://newsletter.pragmaticengineer.com/p/notion-going-native-on-ios-and-android) — Two founding mobile engineers on moving Notion's apps from web-based code to native, plus their performance focus, feature flags and weekly releases.
- [Is there a drop in native iOS and Android hiring at startups?](https://newsletter.pragmaticengineer.com/p/native-vs-cross-platform) — Why fewer startups build native apps first (hiring pain, mature React Native and Flutter) while experienced native engineers stay in demand. (not read: paywall)

## Packages and tools

- [Kotlin](https://kotlinlang.org) — Statically typed JVM, Android and multiplatform language with null safety and full Java interop. · area: runtime
- [CodeSpeak](https://www.codespeak.dev/) — Structured-English spec layer that keeps requirements mapped to code for agent-driven development. · area: ai-llm
- [Scala](https://www.scala-lang.org) — JVM language mixing OO and functional programming; one of Kotlin's influences. · area: runtime
- [Groovy](https://groovy-lang.org) — Dynamic JVM language mentioned as an early alternative to Java. · area: runtime
- [C#](https://learn.microsoft.com/en-us/dotnet/csharp/tour-of-csharp/overview) — Microsoft's language whose faster feature pace (lambdas, properties) showed what Java lacked. · area: runtime
- [Go](https://go.dev) — Google's systems language, discussed in the language-landscape part. · area: runtime
- [Swift](https://www.swift.org) — Apple's language, compared with Kotlin's design choices. · area: runtime
- [JetBrains MPS](https://www.jetbrains.com/mps) — JetBrains' language workbench for building domain-specific languages. · area: build-tooling
- [Junie](https://www.jetbrains.com/junie) — JetBrains' AI coding agent inside its IDEs. · area: ai-llm
- [Cursor](https://cursor.com) — AI-first code editor, cited in the talk about agent-first IDEs. · area: ai-llm

## Worth learning next

- Null safety and flow typing: compare Kotlin smart casts with TypeScript's control-flow narrowing, which you already use in Node.js.
- Interop as an adoption strategy: how TypeScript (JS superset) and Kotlin (Java interop) won where cleaner but incompatible languages didn't.
- Spec-driven development with coding agents: keeping a requirements file the agent reads on every task.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-programming-language-after-kotlin
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c538066b2fdf53)
