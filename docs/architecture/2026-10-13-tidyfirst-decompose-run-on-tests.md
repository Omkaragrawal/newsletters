---
title: "Decompose Run-On Tests"
source: "Software Design: Tidy First?"
date: 2026-10-13
topic: architecture
tags: [testing, refactoring, tdd, engineering-practices]
link: "https://newsletter.kentbeck.com/p/decompose-run-on-tests"
---

## Summary

A Kent Beck archive post (originally 2013) on "run-on tests": one test that does set up, assert, operation, assert, operation, assert in a long chain. Such tests usually come from exploratory coding, and when a late assertion fails you can't tell which operation caused it. He gives a step-by-step way to split them into small, well-named tests without losing coverage.

## Key takeaways

- A run-on test fails non-specifically: a late assertion may be broken by the operation just before it or by an earlier one that left bad state.
- Exploratory "discovery mode" coding naturally grows the biggest existing test; fine while exploring, but don't leave those relics for colleagues.
- Decompose by copying: first copy keeps set up + first assert; next copy keeps set up + the operations needed + the second assert, deleting irrelevant set up; repeat to the last assert, then delete the original.
- Name each test for what failed as it would read in a test runner (e.g. `initializationProducesConsistentNamesAndExperiments`, not `testInitialization`); long descriptive names are fine because they're typed once and read only on failure.
- While splitting, note uncovered paths (e.g. operations in a different order) and add tests for them afterwards; extract shared set up into a setUp function.
- Later tests can drop earlier assertions because the suite runs as a whole; trusting the suite ("composable" tests) keeps each test small.

## Worth learning next

- Kent Beck's Test Desiderata (specific, composable, fast, deterministic) applied to a Jest or Vitest suite.
- Refactoring large integration tests in a Node.js API into focused tests with shared fixtures.
