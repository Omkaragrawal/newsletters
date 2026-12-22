---
title: "C++ Smart Pointers Explained"
source: "The Coding Gopher"
date: 2026-10-03
topic: backend-apis
tags: [cpp, memory-management, raii, concurrency]
link: "https://thecodinggopher.substack.com/p/c-smart-pointers-explained"
gmail_thread: "1a0fe36bb702b29e"
---

## Summary

A compact explainer of C++ smart pointers: RAII, the three ownership models (`unique_ptr`, `shared_ptr`, `weak_ptr`), their memory layout on 64-bit systems, why `make_shared` is usually better than `new`, what is and is not thread-safe, custom deleters and `enable_shared_from_this`. Useful as a mental model of ownership even outside C++.

## Key takeaways

- RAII ties a heap resource to a stack object: when the smart pointer leaves scope its destructor frees the resource, so leaks and dangling pointers go away.
- `unique_ptr` is exclusive and move-only (copying is a compile error); it is 8 bytes, the same as a raw pointer, when the deleter is stateless thanks to empty base optimisation.
- `shared_ptr` is a 16-byte fat pointer (object pointer plus control block with atomic strong and weak counts); `weak_ptr` observes without owning and must `.lock()` before use, which breaks reference cycles.
- `make_shared` does one allocation with the control block and object side by side (better cache locality), but that memory is only returned when both strong and weak counts hit zero, so a long-lived `weak_ptr` pins it.
- Reference counting is atomic, so copying different `shared_ptr` instances across threads is safe; mutating the same instance from two threads, or the pointed-to object, still needs a mutex.
- Never hand out a `shared_ptr` built from raw `this` (double free); inherit `enable_shared_from_this` and call `shared_from_this()`. Custom deleters let a `unique_ptr` close files or sockets.
- Note: one code sample in the email has a typo, `std::make_make_unique`; it should be `std::make_unique`.

## Worth learning next

- How Rust's ownership and `Rc`/`Arc`/`Weak` map onto these C++ models
- Explicit resource management in JavaScript (`using` declarations and `Symbol.dispose`)

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/c-smart-pointers-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fe36bb702b29e)
