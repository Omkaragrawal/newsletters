---
title: "The Importance of Unit Testing"
source: "The Software Engineer Weekly"
date: 2026-01-04
topic: architecture
tags: [testing, tdd, refactoring, code-quality]
link: "https://www.thesweekly.com/p/the-importance-of-unit-testing"
gmail_thread: "19b89bdb9a118cdf"
---

## Summary

A short personal essay on how the author only learned testing at his third job, when a manager told him to reproduce a bug with a failing test before fixing it. From there he explains why unit tests form the base of the testing pyramid, why the suite must be fast, and how a fast suite makes refactoring safe because passing tests prove the code's existing contract still holds.

## Key takeaways

- Fix bugs test-first: write a test that encodes the expected behaviour, watch it fail to prove the bug, change the code, watch it pass — the test then guards against that regression forever.
- Unit tests should be the bulk of the suite (base of the testing pyramid), with integration, end-to-end, smoke and mutation tests layered on top.
- Speed is the feature: a near-instant unit suite gets run constantly, which is what makes aggressive refactoring safe.
- Passing tests define the code's behavioural "contract", so you can rewrite internals freely as long as they stay green.

## Worth learning next

- Fast unit testing in Node.js with the built-in `node:test` runner or Vitest, keeping I/O behind fakes.
- Mutation testing (e.g. Stryker) to check whether your tests would actually catch regressions.

## Source

- Issue on the web: https://www.thesweekly.com/p/the-importance-of-unit-testing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b89bdb9a118cdf)
