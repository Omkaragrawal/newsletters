---
title: "ES.next News: Prettier 2.8; RegExp flag /v; internationalizing numbers; rewrite of ESLint; realms"
source: "ES.next News"
date: 2022-11-29
topic: nodejs
tags: [esnext-news, prettier, regexp, intl, eslint, realms]
link: ""
gmail_thread: "184c467700143b3d"
---

## Summary

The issue covers Prettier 2.8 with cache fixes and TypeScript 4.9 `satisfies` support, the RegExp `/v` flag proposal, and formatting numbers per locale with `toLocaleString()`. It also points to Nicholas Zakas's proposal for a complete ESLint rewrite and an explainer on JavaScript realms and their role in supply-chain attacks.

## Key takeaways

- Prettier 2.8 adds `--cache-location`, fixes a bug where the cache was saved even without `--write`, and formats the TypeScript 4.9 `satisfies` operator.
- The RegExp `/v` flag (`unicodeSets`) supports multi-code-point graphemes in character classes and `\p{}`, nested classes with subtraction and intersection, and better case-insensitive matching of negated classes.
- `number.toLocaleString('de-DE', { style: 'currency', currency: 'EUR' })` formats amounts per locale without a library.
- ESLint's creator proposed a complete rewrite because features like async parsers and rules are hard to add without breaking many users.
- New realms (for example iframes) can be used to bypass security patches in web apps; the realms post introduces the Snow-JS tool to address this.

## Links

- [Prettier 2.8: improved --cache CLI option and TypeScript 4.9 satisfies operator](https://prettier.io/blog/2022/11/23/2.8.0.html) — Release post covering the new `--cache-location` option, a cache bug fix and `satisfies` support. (summary from the issue)
- [ECMAScript proposal: RegExp flag /v](https://2ality.com/2022/11/regexp-v-flag.html) — Axel Rauschmayer explains the `/v` flag and its three features: grapheme-aware classes, set operations on classes and better negated-class matching. (summary from the issue)
- [How to internationalize numbers with JavaScript](https://davidwalsh.name/internationalize-numbers) — David Walsh shows how `toLocaleString()` formats numbers and currencies for different locales. (summary from the issue)
- [Number.prototype.toLocaleString() (MDN)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toLocaleString) — MDN reference for locale-aware number formatting and its options. (summary from the issue)
- [Complete rewrite of ESLint](https://github.com/eslint/eslint/discussions/16557) — GitHub discussion where Nicholas C. Zakas argues it is time for a larger ESLint rewrite to unblock async parsers and rules. (summary from the issue)
- [What is a realm in JavaScript?](https://weizman.github.io/page-what-is-a-realm-in-js/) — Gal Weizman explains realms and how creating new ones is used in supply-chain attacks on web apps, as groundwork for the Snow-JS security tool. (summary from the issue)

## Packages and tools

- [prettier](https://www.npmjs.com/package/prettier) — Code formatter; 2.8 adds --cache-location, fixes cache saving and supports satisfies. · area: build-tooling
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 4.9, whose satisfies operator Prettier now formats. · area: build-tooling
- [eslint](https://github.com/eslint/eslint) — JavaScript linter; a complete rewrite was proposed. · area: build-tooling

## Worth learning next

- Use Intl APIs (`Intl.NumberFormat`) for currency formatting in API responses instead of hand-rolled code.
- Learn the `/v` flag's set operations for cleaner Unicode-aware validation regexes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184c467700143b3d)
