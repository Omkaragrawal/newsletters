---
title: "ES.next News: Promise pools; reading the ES spec"
source: "ES.next News"
date: 2020-09-22
topic: nodejs
tags: [esnext-news, javascript, promises, concurrency, ecmascript-spec]
link: ""
gmail_thread: "174b5f45065fe75a"
---

## Summary

A short issue with two items: an article on limiting how many async tasks run at once by using promise pools, and Read the ECMASpec with us, a community effort to read the ECMAScript specification together.

## Key takeaways

- A promise pool caps how many promises run at the same time, instead of starting everything with `Promise.all()` at once.
- Limiting concurrency protects databases, APIs and file handles from being flooded by thousands of parallel requests.
- Read the ECMASpec with us is a group project for learning to read the ECMAScript specification.

## Links

- [Limiting parallel execution via promise pools](https://medium.com/@arsenyyankovsky/effective-limited-parallel-execution-in-javascript-ea2a1fb9a632) — Explains how to run async work with a fixed maximum number of parallel tasks using promise pools. (summary from the issue)
- [Read the ECMASpec with us](https://readspecwith.us/) — A community site for reading and discussing the ECMAScript specification together. (summary from the issue)

## Worth learning next

- Add a concurrency limit (for example with p-limit or a small pool) to batch jobs that call external APIs.
- Learn the spec's notation (abstract operations, completion records) to answer edge-case questions yourself.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/174b5f45065fe75a)
