---
title: "Taming Temporaries: When Objects Live Past the Semicolon"
source: "Low-Level Lore"
date: 2026-10-03
topic: backend-apis
tags: [cpp, memory-management, object-lifetimes]
link: "https://chessman7.substack.com/p/taming-temporaries-when-objects-live"
gmail_thread: "1a102ab5928cc4a9"
---

## Summary

Part 4 of an 8-part series on C++ object lifetimes, about temporaries: how prvalues are materialised into temporary objects, when those temporaries die, and the two cases where their lifetime is extended (binding a reference directly, and range-for loops, which C++23 made more robust). Each point comes with small runnable examples and sanitizer commands.

## Key takeaways

- A prvalue such as `42` or `std::string("x")` is not an object; binding a reference or calling a member forces temporary materialisation, and the temporary normally dies at the end of the full expression (usually the semicolon).
- Returning a reference to a local temporary always dangles.
- Binding a `const T&` or `T&&` directly to a temporary extends its life to the reference's scope, but not through indirection: `const std::string& s = make_vec()[0];` dangles because the vector dies at the semicolon.
- Before C++23, `for (x : f(temporary()))` destroyed inner temporaries before the loop ran; C++23 (P2718R0) keeps all temporaries in the range expression alive until the loop ends.
- Catch these bugs with `-fsanitize=address`; dangling references often "work" in debug builds and fail in production. When in doubt, store the value in a named variable.

## Worth learning next

- How garbage-collected runtimes such as V8 avoid this class of bug, and where native Node.js addons can still hit it

## Source

- Issue on the web: https://chessman7.substack.com/p/taming-temporaries-when-objects-live
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a102ab5928cc4a9)
