---
title: "ES.next News: GitHub Super Linter; OpenJS World videos; ESM in Node.js; date time API “Temporal”; JS evolution"
source: "ES.next News"
date: 2020-06-30
topic: nodejs
tags: [esnext-news, linting, github-actions, es-modules, temporal, openjs]
link: ""
gmail_thread: "17305799e9169eda"
---

## Summary

GitHub introduced Super Linter, a single action that runs linters for many languages, and the OpenJS World 2020 talks were posted as a 70-video playlist. The issue also covers publishing native ESM for Node.js with require() fallbacks, Igalia's introduction to the Temporal date and time API, and a JS Party episode on keeping up with changing JavaScript syntax.

## Key takeaways

- GitHub Super Linter bundles linters for many languages into one GitHub Action, so a repo can lint everything in CI with one workflow.
- All 70 OpenJS World 2020 talks are available as a YouTube playlist.
- Mikeal Rogers describes shipping native ESM in Node.js while still offering a require() fallback and staying compatible with frontend compilers.
- Temporal is a proposed JavaScript API for dates, times and timestamps, worked on by Igalia with Bloomberg, to fix Date's problems.
- JS Party discussed how tools and developers keep up as JavaScript syntax evolves.

## Links

- [Introducing GitHub Super Linter: one linter to rule them all](https://github.blog/2020-06-18-introducing-github-super-linter-one-linter-to-rule-them-all/) — GitHub's announcement of a single action that runs linters for many languages. (summary from the issue)
- [Video playlist: OpenJS World 2020](https://www.youtube.com/playlist?list=PLyspMSh4XhLP-mqulUMcaqTbLo-ZJxSX5) — The 70 recorded talks from OpenJS World 2020. (summary from the issue)
- [Native ESM in Node.js with require() fallbacks and support for all frontend compilers](https://dev.to/mikeal_2/native-esm-in-node-js-w-require-fallbacks-and-support-for-all-front-end-compilers-2ded) — Mikeal Rogers on publishing packages as native ESM while keeping CommonJS consumers and bundlers working. (summary from the issue)
- [Temporal: API for dates, times, and timestamps](https://blogs.igalia.com/compilers/2020/06/23/dates-and-times-in-javascript/) — Igalia's introduction to the Temporal proposal. (summary from the issue)
- [Evolving alongside the ever-changing JavaScript syntax](https://changelog.com/jsparty/131) — A 67-minute JS Party episode on keeping pace with JavaScript's changing syntax. (summary from the issue)

## Packages and tools

- [GitHub Super Linter](https://github.blog/2020-06-18-introducing-github-super-linter-one-linter-to-rule-them-all/) — GitHub Action that runs linters for many languages in one workflow. · area: devops-infra

## Worth learning next

- Adding a lint workflow to CI with GitHub Actions for a Node.js monorepo.
- Dual-publishing CommonJS and ESM with the package.json `exports` field.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17305799e9169eda)
