---
title: "ES.next News: TC39 meeting; V8 v9.1; Prettier 2.3; Deno 1.10; dependency managers; funding Babel"
source: "ES.next News"
date: 2021-05-18
topic: nodejs
tags: [esnext-news, javascript, v8, prettier, deno, open-source-funding]
link: ""
gmail_thread: "1797f9dcb42c2dab"
---

## Summary

The issue covers SpiderMonkey's notes from the April TC39 meeting and three releases: V8 9.1 with top-level `await` and private field checks, Prettier 2.3, and Deno 1.10. Christoph Nakazawa argues that dependency managers don't really manage dependencies, and Babel explains why it is running out of money despite millions of users.

## Key takeaways

- V8 9.1 ships top-level `await` without a flag and private brand checks (`#field in obj`).
- Prettier 2.3 formats assignments more consistently, stops breaking short object keys onto new lines and makes Handlebars support official; expect diffs when upgrading.
- Deno 1.10 improves its test runner, supports structured clone in Web Workers, adds the Web Storage API (`localStorage`) and allows remote import maps.
- Package managers install packages but leave updating, deduplicating and finding unused dependencies to you; dedicated tools are needed for that.
- Babel's funding update says donations don't cover its maintainers' salaries, even though the project is used by millions.

## Links

- [TC39 meeting, April 19-21 2021](https://spidermonkey.dev/blog/2021/05/10/tc39.html) — The SpiderMonkey team's notes on proposals discussed at the April TC39 meeting. (summary from the issue)
- [V8 v9.1: top-level `await`, private field checks, etc.](https://v8.dev/blog/v8-release-91) — V8's release notes for 9.1. (summary from the issue)
- [Prettier 2.3: assignments are consistent, short keys non-breaking, Handlebars official](https://prettier.io/blog/2021/05/09/2.3.0.html) — Prettier's release post for 2.3. (summary from the issue)
- [Deno 1.10](https://deno.com/blog/v1.10) — Deno's release post covering the improved test runner, structured clone in workers, Web Storage and remote import maps. (summary from the issue)
- [Dependency managers don't manage dependencies](https://cpojer.net/posts/dependency-managers-dont-manage-your-dependencies) — Christoph Nakazawa on the dependency chores package managers leave undone, like updates and removing unused packages. (summary from the issue)
- [Babel is used by millions, so why are we running out of money?](https://babeljs.io/blog/2021/05/10/funding-update.html) — Babel's funding update on the gap between its usage and its income. (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine; 9.1 ships top-level await and private brand checks. · area: runtime
- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 2.3 changes assignment formatting and makes Handlebars official. · area: build-tooling
- [Deno](https://deno.land/) — JavaScript/TypeScript runtime; 1.10 improves testing and adds Web Storage and remote import maps. · area: runtime
- [@babel/core](https://www.npmjs.com/package/@babel/core) — JavaScript compiler whose maintainers posted a funding update. · area: build-tooling

## Worth learning next

- Tools for dependency hygiene in Node projects (depcheck, npm-check-updates, Renovate).
- Supporting the open-source projects your stack depends on (Open Collective, GitHub Sponsors).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1797f9dcb42c2dab)
