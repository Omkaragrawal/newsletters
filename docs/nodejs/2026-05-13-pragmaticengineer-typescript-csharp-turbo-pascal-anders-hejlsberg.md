---
title: "TypeScript, C# and Turbo Pascal with Anders Hejlsberg"
source: "The Pragmatic Engineer"
date: 2026-05-13
topic: nodejs
tags: [typescript, programming-languages, compilers, async-await, ai-assisted-coding, podcast]
link: "https://newsletter.pragmaticengineer.com/p/typescript-c-and-turbo-pascal-with"
gmail_thread: "19e225416849a796"
---

## Summary

A podcast episode with Anders Hejlsberg, who designed Turbo Pascal, Delphi, C# and TypeScript. He walks through his career from a first compiler on an HP 2100 to Borland and three decades at Microsoft, and explains why tooling mattered as much as the language for TypeScript's success. The second half covers how the TypeScript compiler is built for editors, how he uses AI today, which languages suit AI-assisted development, and how the craft shifts toward reviewing code that agents write.

## Key takeaways

- The TypeScript compiler is built for the editor, not the batch build: with 500 files open it keeps the ASTs of 499 cached, rebuilds only the edited file, and resolves just the types needed at the cursor (lazy evaluation, deferred imports, functional style).
- A language wins on the whole workflow: Turbo Pascal shipped with an IDE and debugger, and TypeScript's language service (later the Language Server Protocol) drove its adoption as much as the type system.
- "10x better at 1/10th of the price": Turbo Pascal sold for $49.95 against $500 compilers and was faster and more interactive.
- async/await spread across languages because compilers can generate the state machines that humans hate writing by hand (moving stack state into objects, giant switch statements).
- TypeScript exists because the team refused to productize a C#-to-JavaScript cross-compiler; the bet was that top JS developers want to keep writing JavaScript, so fix JavaScript instead.
- Moving TypeScript from CodePlex to GitHub in 2014 and developing in the open is what made it good.
- AI is best at the languages it saw most in training (TypeScript, Python), not the "best designed" ones; it still struggles with compiler work where types, binding and parsing interact.
- The original C# design team was six people meeting three times a week; experience matters more than headcount. Language design is a 10-year play: version three is where it gets great.

## Links

### Episode

- [Episode on YouTube](https://www.youtube.com/watch?v=K-Xv8D8NjTk) — Full video interview with timestamps for each part of the conversation (not read: failed)

### Takeaway references

- [What is lazy evaluation in TypeScript](https://www.educative.io/answers/what-is-lazy-evaluation-in-typescript) — Explainer on deferring computation until a value is needed, linked from the compiler-design takeaway. (not read: fetch limit)
- [TypeScript 5.9 release notes](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-9.html) — The release that added deferred imports (`import defer`), cited as an example of the compiler's lazy design. (not read: fetch limit)

### Related Pragmatic Engineer deep dives

- [Microsoft's developer tools roots](https://newsletter.pragmaticengineer.com/p/microsofts-developer-tools-roots) — History of Microsoft as a developer-tools company. (not read: fetch limit)
- [50 Years of Microsoft and developer tools](https://newsletter.pragmaticengineer.com/p/50-years-of-microsoft) — Conversation with Scott Guthrie on five decades of Microsoft dev tools. (not read: fetch limit)
- [How Linux is built](https://newsletter.pragmaticengineer.com/p/how-linux-is-built-with-greg-kroah) — Interview with Greg Kroah-Hartman on how the Linux kernel is developed and maintained. (not read: fetch limit)
- [How will AI change operating systems? Part 1: Ubuntu and Linux](https://newsletter.pragmaticengineer.com/p/ubuntu-and-ai) — How AI may change Ubuntu and Linux distributions. (not read: fetch limit)
- [How Uber uses AI for development: inside look](https://newsletter.pragmaticengineer.com/p/how-uber-uses-ai-for-development) — Inside view of Uber's AI tooling for its engineers. (not read: fetch limit)

### Mentioned in the episode

- [Turbo Pascal](https://en.wikipedia.org/wiki/Turbo_Pascal) — Borland's fast, cheap Pascal compiler and IDE that Anders created. (not read: fetch limit)
- [Borland](https://en.wikipedia.org/wiki/Borland) — The dev tools company where Anders spent nearly a decade. (not read: fetch limit)
- [Delphi](https://en.wikipedia.org/wiki/Delphi_(software)) — Borland's visual Object Pascal environment, Anders' next language after Turbo Pascal. (not read: fetch limit)
- [Visual Basic](https://learn.microsoft.com/en-us/dotnet/visual-basic) — Microsoft's productivity-focused language whose ease C# tried to match. (not read: fetch limit)
- [Visual J++](https://en.wikipedia.org/wiki/Visual_J%2B%2B) — Microsoft's Java tooling that Anders was first hired to architect. (not read: fetch limit)
- [Java](https://en.wikipedia.org/wiki/Java_(programming_language)) — The language at the centre of the Sun vs Microsoft dispute. (not read: fetch limit)
- [Sun Microsystems Inc. and Microsoft (legal archive)](https://news.microsoft.com/case-archives/sun-microsystems-inc-and-microsoft) — Microsoft's archive of the 1997-2001 Java lawsuit that pushed it to build C# and .NET. (not read: fetch limit)
- [.NET](https://dotnet.microsoft.com) — The runtime platform C# was built for. (not read: fetch limit)
- [Roslyn](https://en.wikipedia.org/wiki/Roslyn_(compiler)) — The C# and VB compiler rewritten as an open compiler platform with APIs for tooling. (not read: fetch limit)
- [Async/await](https://en.wikipedia.org/wiki/Async/await) — The pattern C# popularised and many languages, JavaScript included, later adopted. (not read: fetch limit)
- [Go](https://go.dev/) — Mentioned in the discussion of languages and performance (the TypeScript compiler's native port uses Go). (not read: fetch limit)
- [JavaScript](https://en.wikipedia.org/wiki/JavaScript) — Its strengths and weaknesses are discussed as the base TypeScript builds on. (not read: fetch limit)
- [Brendan Eich's website](https://brendaneich.com) — Site of JavaScript's creator. (not read: fetch limit)
- [Luke Hoban's website](https://lukehoban.com) — Site of an early TypeScript co-creator. (not read: fetch limit)
- [Language Server Protocol](https://en.wikipedia.org/wiki/Language_Server_Protocol) — The editor-to-language-service protocol that grew out of TypeScript-style tooling. (not read: fetch limit)
- [Caml](https://caml.inria.fr) — ML-family functional language mentioned in the compiler discussion. (not read: fetch limit)
- [PHP](https://www.php.net) — Mentioned among languages that stayed relevant through ecosystem size. (not read: fetch limit)
- [Algorithms + Data Structures = Programs (Wirth, 1976)](https://www.cl72.org/110dataAlgo/Algorithms%20%20%20Data%20Structures%20=%20Programs%20%5BWirth%201976-02%5D.pdf) — Niklaus Wirth's classic, Anders' book recommendation. (not read: fetch limit)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript and its compiler/language service; recent versions add deferred imports. · area: build-tooling

## Worth learning next

- How the TypeScript language service and LSP work, to understand why editor latency drives compiler design.
- How async/await compiles to state machines (in C# and in JS transpilers), useful for reasoning about Node.js async stack traces.
- Which TypeScript patterns work well with coding agents in a Node.js backend codebase.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/typescript-c-and-turbo-pascal-with
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e225416849a796)
