---
title: "ES.next News: Querying package dependencies"
source: "ES.next News"
date: 2022-10-11
topic: nodejs
tags: [esnext-news, npm, npm-query, jq, dependencies]
link: ""
gmail_thread: "183c72f978b95c42"
---

## Summary

A single-topic issue built around a short video by Elijah Manor on combining `npm query` with jq to inspect a project's dependency tree. It points to GitHub's announcement of the dependency selector syntax, the selector specification and jq's homepage.

## Key takeaways

- `npm query` is a top-level command since npm 8.16.0; it takes a CSS-like dependency selector and returns matching dependencies as a JSON array.
- Piping the output into jq lets you filter, map and reshape the results, for example to list packages by license or find specific install scripts.
- The selector syntax is defined in npm's Dependency Selector Syntax spec (v1.0.0).
- The video is about five and a half minutes long, a quick way to learn the workflow.

## Links

- [Use npm query and jq to dig into your package dependencies (video)](https://www.youtube.com/watch?v=h_ZpixOgKDY) — Elijah Manor's 5:32 video showing how to take `npm query` output and manipulate it with jq. (summary from the issue)
- [Introducing the new npm dependency selector syntax](https://github.blog/changelog/2022-08-03-introducing-the-new-npm-dependency-selector-syntax/) — GitHub changelog post announcing `npm query` in npm 8.16.0 and the selector syntax it accepts. (summary from the issue)
- [Dependency Selector Syntax specification](https://docs.npmjs.org/cli/v8/using-npm/dependency-selectors#dependency-selector-syntax-v100) — npm docs page defining the selectors `npm query` understands. (summary from the issue)
- [jq](https://stedolan.github.io/jq/) — Homepage of jq, a command-line tool that slices, filters, maps and transforms JSON the way sed and awk handle text. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager; `npm query` (since 8.16.0) selects dependencies with CSS-like selectors. · area: build-tooling
- [jq](https://stedolan.github.io/jq/) — Command-line JSON processor used to filter `npm query` output. · area: cli-terminal

## Worth learning next

- Write a few `npm query` selectors for audits, such as finding packages with install scripts or a given license.
- Learn core jq filters (`select`, `map`, `group_by`) for working with JSON in scripts.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/183c72f978b95c42)
