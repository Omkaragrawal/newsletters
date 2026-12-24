---
title: "I struggled with \"API testing\" until I learned these 53 techniques"
source: "System Design One (Neo Kim)"
date: 2026-08-31
topic: backend-apis
tags: [api-testing, testing, integration-testing, regression-testing, ci-cd]
link: "https://newsletter.systemdesign.one/p/api-testing-types"
gmail_thread: "1a0578e03a3cc622"
---

## Summary

Part 1 of a series on API testing techniques (issue 173). It lists 25 testing types, from smoke and functional testing through contract, load, latency, concurrency and auth testing, and for each gives a plain explanation, an analogy, the trade-offs and why it matters. The free preview covers the first seven: smoke, functional, unit, integration, end-to-end, regression and acceptance testing; the rest, starting with negative testing, is for paid subscribers. A sponsor slot is left out. Part 2 continues the series a week later.

## Key takeaways

- Run smoke tests first in CI on a handful of critical endpoints (health check, login, a basic read) and stop the pipeline if they fail; passing only means the API answered, not that it answered correctly.
- Functional tests check each endpoint against its spec on happy and unhappy paths (missing fields, invalid tokens, malformed payloads); assert what clients rely on, not incidental details, or the suite becomes a brittle maintenance tax.
- Unit tests with mocked dependencies are the fastest feedback and the base of the pyramid, but 100% unit coverage can still fail when components interact.
- Integration tests chain real workflow calls (create, read, update, delete) against realistic databases and queues to catch serialisation, transaction and auth-propagation bugs; keep a small critical suite per workflow and run heavier scenarios nightly.
- Keep end-to-end suites small and focused on the most important business journeys, because they are the most realistic and the most expensive to maintain.
- Run regression tests on every merge request and block merges on failure: most production bugs come from side effects of changing existing code.
- Acceptance tests check the API against the agreed business criteria; they are the final sign-off before release, too slow to run on every commit.

## Links

- [API testing types, part 1](https://newsletter.systemdesign.one/p/api-testing-types) — The issue itself; the email is a free preview of a paid post.
- [API testing types, part 2](https://newsletter.systemdesign.one/p/types-of-api-testing) — The follow-up issue covering the remaining techniques. (not read: fetch limit)

## Worth learning next

- Consumer-driven contract testing (for example with Pact) between two of your Node.js services.
- Set up a CI stage order of smoke, then unit, then integration tests, with a nightly job for heavier E2E and load tests.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/api-testing-types
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0578e03a3cc622)
