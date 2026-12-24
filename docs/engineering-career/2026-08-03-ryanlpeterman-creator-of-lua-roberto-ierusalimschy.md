---
title: "Creator of Lua: Scripting, Programming Languages, Predictions | Roberto Ierusalimschy"
source: "The Peterman Pod"
date: 2026-08-03
topic: engineering-career
tags: [programming-languages, compilers, language-design, lua, jit]
link: "https://www.developing.dev/p/creator-of-lua-scripting-programming"
gmail_thread: "19fc7c5e2a8911c7"
---

## Summary

Ryan Peterman interviews Roberto Ierusalimschy, creator of Lua, with a full
transcript in the email. They cover what makes Lua a scripting language built
to be embedded in C/C++ hosts (games like World of Warcraft and Roblox), how it
compares with Python, how LuaJIT's trace compiler works and why JITs are hard,
the role of type systems in compilation, how C and Lua call each other, Lua's
design decisions (no committee, late booleans, 1-based indexing), what AI means
for languages, and which languages to study to become a better engineer.

## Key takeaways

- Lua was written as a library first: the host program (C main loop) creates a Lua state and calls into it, which makes it strong at embedding, not just extending; Python is the reverse, easiest when the main program is in Python.
- Cross-language calls are just function pointers: C registers named function pointers in the Lua state, and a Lua function is, from C's side, a bytecode array handed to the interpreter; calls can nest C to Lua to C recursively.
- A fresh Lua state has no functions at all (no file access), so the host decides exactly what scripts can touch: a cheap sandbox for end-user scripting, even inside a Python finance system.
- Trace JITs record a hot loop with calls inlined and specialise it to observed types (for example integers); when a guard fails (a float appears) the hard part is rebuilding the interpreter state and call stack that never existed. Compilation of any kind can be about 10x faster than interpreting.
- Types speed up compilation only when they are guaranteed: C's types fix memory layout and pick machine instructions, while TypeScript's unenforced types can't be used that way, and type inference for dynamic languages mostly yields types too generic to help.
- Design rule: "when in doubt, leave it out", since adding a feature later is far easier than removing one; small teams keep conceptual integrity that committees lose. With AI writing code, a simple language with no hidden mechanisms matters more, because humans still have to verify the output.

## Links

- [Roberto Ierusalimschy](https://en.wikipedia.org/wiki/Roberto_Ierusalimschy) — Brazilian computer scientist and professor at PUC-Rio who created Lua; he also wrote LPeg and teaches a course on building languages.
- [Episode on YouTube](https://youtu.be/jCZnFKk6M9A) — The full video interview. (not read: failed)
- [Episode on Spotify](https://open.spotify.com/episode/3SWEjGkoNCdgSEvOA1sU1A) — Audio version of the episode. (not read: failed)
- [The Peterman Pod on Apple Podcasts](https://podcasts.apple.com/us/podcast/the-peterman-pod/id1777363835) — The show's Apple Podcasts listing. (not read: failed)
- [Lua](https://en.wikipedia.org/wiki/Lua) — Compact embeddable language from PUC-Rio (1993) with a portable C interpreter and a simple C API; used in Roblox, World of Warcraft, Neovim, Redis and Lightroom.
- [C](https://en.wikipedia.org/wiki/C_(programming_language)) — Dennis Ritchie's procedural language from Bell Labs with low-level memory access and little runtime overhead; Lua's portability rests on it.
- [C++](https://en.wikipedia.org/wiki/C%2B%2B) — Stroustrup's compiled extension of C focused on efficiency and hardware control, the usual host for game engines that embed Lua.
- [JavaScript](https://en.wikipedia.org/wiki/JavaScript) — Dynamically typed language that runs in browsers and in runtimes like Node.js; Roberto calls it a dynamic language rather than a scripting one.
- [LuaJIT](https://en.wikipedia.org/wiki/LuaJIT) — Mike Pall's Lua runtime with an interpreter plus a tracing JIT that records hot paths as linear traces and optimises them by inlining and removing dispatch overhead.
- [Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) — Translating bytecode to machine code at runtime and caching it for the current hardware; the cost is startup delay that grows with optimisation effort.
- [Application binary interface](https://en.wikipedia.org/wiki/Application_binary_interface) — The low-level contract (data layout, calling conventions, system calls) compiled code uses; its churn across architectures is one reason Roberto avoids writing JITs.
- [API](https://en.wikipedia.org/wiki/API) — A software interface that exposes what callers need and hides internals; Lua's standalone interpreter is just one client of the same C API.
- [eval](https://en.wikipedia.org/wiki/Eval) — Running a string as code at runtime; untrusted input to eval enables code injection. Lua's `load` instead compiles code into a function you call later.
- [TypeScript](https://en.wikipedia.org/wiki/TypeScript) — JavaScript with optional static types checked at compile time and erased in the emitted JavaScript, so types aren't enforced at runtime.
- [Intel 8080](https://en.wikipedia.org/wiki/Intel_8080) — Intel's 1974 8-bit CPU with a 64 KB address space that powered the Altair 8800; Roberto suggests its simple assembler for learning how machines work.

## Packages and tools

- [Lua](https://www.lua.org/) — Small embeddable scripting language with a C API, built as a library. · area: runtime
- [LuaJIT](https://luajit.org/) — Tracing just-in-time compiler and runtime for Lua by Mike Pall. · area: runtime

## Worth learning next

- How Node.js native addons (N-API) and V8 embedding mirror Lua's state and function-pointer model, and how to sandbox untrusted scripts in a Node service.
- How V8's JIT tiers specialise on observed types and deoptimise, and why keeping variables monomorphic in hot Node.js paths helps.
- Studying one functional language (Haskell or Scheme) to sharpen design sense, as Roberto recommends.

## Source

- Issue on the web: https://www.developing.dev/p/creator-of-lua-scripting-programming
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fc7c5e2a8911c7)
