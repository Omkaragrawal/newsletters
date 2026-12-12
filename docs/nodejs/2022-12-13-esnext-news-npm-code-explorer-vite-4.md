---
title: "ES.next News: Npm code explorer; Vite 4.0; Rome v11; ES proposal “iterator helpers”; new Ecma members"
source: "ES.next News"
date: 2022-12-13
topic: nodejs
tags: [esnext-news, npm, vite, rome, iterator-helpers, ecma]
link: ""
gmail_thread: "1850bd711a8c64a7"
---

## Summary

The last issue of 2022 (the newsletter returned on 10 January 2023) covers npm's new code explorer for browsing package contents on npmjs.com, Vite 4.0 moving to Rollup 3, and Rome v11. It also explains the Iterator Helpers proposal and lists new Ecma International members, including Shopify and Vercel.

## Key takeaways

- npmjs.com now has a code explorer with syntax highlighting for .js, .ts, .md, .json and more, and you can view files of any previous version, handy for checking what a dependency actually ships.
- Vite 4.0 is built on Rollup 3, which simplified its internal asset handling.
- Rome v11 adds TypeScript 4.9 `satisfies`, optional-semicolon formatting, new lints (`noExplicitAny`, `useFlatMap`, `noConstAssign`, `useValidForDirection`), suppression comments and import sorting.
- The Iterator Helpers proposal adds `.map()`, `.filter()`, `.take()` and similar methods directly on iterators.
- New Ecma members: Indeed (ordinary), ServiceNow and Shopify (associate), Vercel (SME) and Osaka Metropolitan University (non-profit).

## Links

- [Explore the content of your npm packages with the new code explorer](https://github.blog/changelog/2022-12-06-explore-the-content-of-your-npm-packages-with-the-new-code-explorer/) — GitHub changelog post on viewing package files, with syntax highlighting and older versions, on npmjs.com. (summary from the issue)
- [Vite 4.0 is out](https://vitejs.dev/blog/announcing-vite4.html) — Announcement of Vite 4, which moves to Rollup 3 and simplifies asset handling. (summary from the issue)
- [Announcing Rome v11](https://rome.tools/blog/2022/12/06/rome11/) — Release post for Rome 11 with `satisfies` support, new lints and lint groups, suppression comments and import sorting. (summary from the issue)
- [ECMAScript proposal: iterator helpers](https://2ality.com/2022/12/iterator-helpers.html) — Axel Rauschmayer explains the utility methods the proposal adds for working with iterable data. (summary from the issue)
- [Iterator Helpers proposal](https://github.com/tc39/proposal-iterator-helpers) — The TC39 proposal repo for `.map()`, `.filter()`, `.take()` and other iterator methods. (summary from the issue)
- [Ecma International welcomes new members](https://www.ecma-international.org/news/ecma-international-welcomes-new-members-6/) — News post listing Indeed, ServiceNow, Shopify, Vercel and Osaka Metropolitan University as new members. (summary from the issue)
- [Join Ecma: membership categories](https://www.ecma-international.org/about-ecma/join-ecma/) — Ecma page explaining what each membership level means. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package registry and CLI; npmjs.com gains a code explorer for package contents. · area: build-tooling
- [vite](https://www.npmjs.com/package/vite) — Dev server and build tool; 4.0 moves to Rollup 3. · area: build-tooling
- [rollup](https://www.npmjs.com/package/rollup) — Bundler; version 3 now powers Vite 4. · area: build-tooling
- [Rome](https://rome.tools/) — Formatter and linter toolchain; v11 adds satisfies support, new lints, suppression comments and import sorting. · area: build-tooling

## Worth learning next

- Use the npm code explorer to inspect what a dependency publishes before adding it to a service.
- Try iterator helpers (in modern V8/Node) for lazy data pipelines instead of building intermediate arrays.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1850bd711a8c64a7)
