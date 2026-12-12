---
title: "ES.next News: TC39 meeting in June; Rome Tools 0.6.0; aborting asynchronous tasks; querying node_modules"
source: "ES.next News"
date: 2022-06-14
topic: nodejs
tags: [esnext-news, tc39, rome, abortcontroller, cli]
link: ""
gmail_thread: "181625ad6c796a44"
---

## Summary

At the June 2022 TC39 meeting, "Array find from last" reached stage 4 and the array grouping methods were renamed. Rome Tools 0.6.0 brings its formatter closer to Prettier and adds a first linter, a guide shows the many uses of `AbortController`, and qnm is a CLI for querying the node_modules folder.

## Key takeaways

- TC39 June 2022: Array find from last reached stage 4; Symbols as WeakMap keys stage 3; String.dedent, duplicate named capture groups and JSON.parse source text access stage 2; faster promise adoption and RegExp atomic operators stage 1.
- The proposed `.groupBy()` and `.groupByToMap()` were renamed `.group()` and `.groupToMap()`.
- Rome 0.6.0's formatter output is closer to Prettier's and 20-30% faster, and the linter now has a foundation and its first rules.
- `AbortController` can cancel `fetch()` requests, add abort support to legacy APIs, remove event listeners via a signal, and abort your own classes' work; static helpers include `AbortSignal.timeout()`, `AbortSignal.any()` and `throwIfAborted()`.
- qnm offers interactive fuzzy search of node_modules, explains why a package was installed, supports monorepos and shows release dates and latest versions.

## Links

- [Updates from the 90th TC39 meeting](https://dev.to/hemanth/updates-from-the-90th-tc39-meeting-1789) — A roundup of the June 2022 TC39 meeting's stage changes and the grouping-method rename. (summary from the issue)
- [Rome Tools 0.6.0 changelog](https://github.com/rome/tools/blob/main/CHANGELOG.md#060) — Changelog entry for Rome 0.6.0 with a faster, more Prettier-like formatter and the first linter rules. (summary from the issue)
- [AbortController is your friend](https://whistlr.info/2022/abortcontroller-is-your-friend/) — Sam Thorogood's tips for aborting async work with controllers and signals, from fetch to event listeners and React effects. (summary from the issue)
- [qnm](https://github.com/ranyitz/qnm) — Repo for a CLI that queries and explains what's in node_modules. (summary from the issue)

## Packages and tools

- [Rome](https://github.com/rome/tools) — Rust toolchain for web code; 0.6.0 improves the formatter and adds a linter. · area: build-tooling
- [qnm](https://github.com/ranyitz/qnm) — CLI to search node_modules, explain why packages are installed and show versions. · area: cli-terminal

## Worth learning next

- Pass an `AbortSignal` through service layers so client disconnects cancel downstream database and HTTP calls.
- Use `npm explain` or qnm to track down why duplicate or vulnerable packages are installed.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181625ad6c796a44)
