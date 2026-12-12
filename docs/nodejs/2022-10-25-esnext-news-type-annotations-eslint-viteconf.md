---
title: "ES.next News: ES proposal “Type Annotations”; ESLint v8.26.0; ESLint in practice; ViteConf 2022 videos; Nordic.js 2022 videos"
source: "ES.next News"
date: 2022-10-25
topic: nodejs
tags: [esnext-news, tc39, type-annotations, eslint, conference-talks]
link: ""
gmail_thread: "1840f4880e0a3305"
---

## Summary

The issue leads with a NodeConf EU talk by Gil Tayar on the Stage 1 "Type Annotations" proposal, which would let JavaScript carry type syntax that engines ignore. It also covers ESLint 8.26.0, a case study of ESLint use on the CesiumJS project, and two batches of conference videos from ViteConf 2022 and Nordic.js 2022.

## Key takeaways

- The Type Annotations proposal (Stage 1) adds optional type syntax to JavaScript; engines ignore it at runtime while tools like TypeScript and Flow use it for checking.
- ESLint 8.26.0 lets `no-implicit-globals` honour `/*exported*/` comments.
- The `ESLINT_USE_FLAT_CONFIG` environment variable gives more control over switching between the old config and the new flat config.
- `npm init @eslint/config --config semistandard` creates a config from a shared preset via the new `--config` option.
- CesiumJS runs ESLint in the editor, in pre-commit hooks and in CI, uses shareable configs, and used ESLint to move its code from ES3 to ES2020.
- ViteConf 2022 published 42 talks and Nordic.js 2022 published 28.

## Links

- [Typed JavaScript? For real? The "type annotations" proposal (video)](https://www.youtube.com/watch?v=5A-_mPNo2nQ) — Gil Tayar's 26-minute NodeConf EU talk introducing the Type Annotations proposal and what it would mean for JavaScript. (summary from the issue)
- [Type Annotations proposal](https://github.com/tc39/proposal-type-annotations) — The Stage 1 TC39 proposal repo for optional, runtime-ignored type annotations in JavaScript. (summary from the issue)
- [ESLint v8.26.0 released](https://eslint.org/blog/2022/10/eslint-v8.26.0-released/) — Release post covering `/*exported*/` support in `no-implicit-globals`, the flat-config environment variable and the `--config` option for config creation. (summary from the issue)
- [ESLint use at Cesium through years of a changing ecosystem](https://eslint.org/blog/2022/10/cesium-eslint-case-study/) — Case study on how the CesiumJS 3D geospatial library uses ESLint in editors, hooks and CI, and how it helped migrate from ES3 to ES2020. (summary from the issue)
- [ViteConf 2022 talks (videos)](https://www.youtube.com/watch?v=Znd11rVHQOE) — Recordings of 42 talks about tools and frameworks in the Vite ecosystem. (summary from the issue)
- [Nordic.js 2022 talks (playlist)](https://www.youtube.com/playlist?list=PLGP3VO5jDf8y7olqgp-BGh3XsphRrnZ7M) — Playlist of 28 JavaScript talks from Nordic.js 2022. (summary from the issue)

## Packages and tools

- [typescript](https://www.npmjs.com/package/typescript) — Type checker that would read the proposed type annotations. · area: build-tooling
- [flow-bin](https://www.npmjs.com/package/flow-bin) — Flow static type checker, named as another consumer of type annotations. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — JavaScript linter; 8.26.0 adds /*exported*/ support, ESLINT_USE_FLAT_CONFIG and a --config option for config creation. · area: build-tooling
- [@eslint/create-config](https://www.npmjs.com/package/@eslint/create-config) — Utility behind `npm init @eslint/config`; gains a --config option to start from a shared config. · area: build-tooling
- [cesium](https://www.npmjs.com/package/cesium) — CesiumJS open-source library for 3D geospatial visualisation, the subject of the ESLint case study. · area: frontend-ui
- [vite](https://www.npmjs.com/package/vite) — Build tool and dev server whose ecosystem ViteConf covers. · area: build-tooling

## Worth learning next

- Read the Type Annotations proposal to see which TypeScript syntax would and wouldn't be allowed.
- Prepare a Node project for ESLint's flat config (`eslint.config.js`).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1840f4880e0a3305)
