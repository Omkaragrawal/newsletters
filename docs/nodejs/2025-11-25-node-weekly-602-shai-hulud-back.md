---
title: "Node Weekly #602: Guess who's back, back again? Shai-Hulud."
source: "Node Weekly"
date: 2025-11-25
topic: nodejs
tags: [node-weekly, supply-chain-security, npm, type-stripping, prisma]
link: "https://nodeweekly.com/issues/602"
gmail_thread: "19abc2f92b715d19"
---

## Summary

Shai-Hulud 2.0, a self-spreading npm worm that steals GitHub, npm and cloud credentials and uses them to publish more infected packages, is back in a wide-reaching attack. Marco Ippolito tells the story of how type stripping came to Node and his work on an experimental config file. The issue also notes Node 20.19.6, Node 24 on AWS Lambda, Prisma 7.0 making the Rust-free client the default, Mongoose 9.0, and several TC39 proposals advancing.

## Key takeaways

- Shai-Hulud 2.0 harvests developer credentials from install-time scripts and republishes infected versions of the victim's packages; scan dependencies (Corridor offers a `package.json` checker) and rotate credentials if exposed.
- Node 24 is now a Lambda runtime (`nodejs24.x`), supported until April 30, 2028.
- Node 20.19.6 updates root certificates and OpenSSL and deprecates HTTP/2 priority signalling.
- Node's `--experimental-config-file` lets you set options in a config file instead of CLI flags.
- Prisma 7.0 makes the Rust-free client the default; Mongoose 9.0 is a new major.
- TC39 advanced Iterator Sequencing, Await dictionary, Joint Iteration and Iterator Join proposals.

## Links

- [How a Summer in Abruzzo Helped Bring Type Stripping to Node.js](https://satanacchio.hashnode.dev/the-summer-i-shipped-type-stripping) — Marco Ippolito's personal account of shipping type stripping and his work on a config file feature. (summary from the issue)
- [Running TypeScript natively](https://nodejs.org/en/learn/typescript/run-natively) — Node's guide to type stripping. (summary from the issue)
- [--experimental-config-file](https://nodejs.org/api/cli.html#--experimental-config-fileconfig) — CLI docs for loading Node options from a config file. (summary from the issue)

### Shai-Hulud 2.0

- [GitLab discovers widespread npm supply chain attack](https://about.gitlab.com/blog/gitlab-discovers-widespread-npm-supply-chain-attack/) — A self-spreading worm steals credentials and uses them to publish more infected npm packages. (summary from the issue)
- [Ongoing supply chain attack targets CrowdStrike npm packages](https://socket.dev/blog/ongoing-supply-chain-attack-targets-crowdstrike-npm-packages) — The earlier Shai-Hulud wave. (summary from the issue)
- [Wiz on Shai-Hulud 2.0](https://www.wiz.io/blog/shai-hulud-2-0-ongoing-supply-chain-attack) — Wiz's coverage of the ongoing attack. (summary from the issue)
- [Snyk on the Sha1-Hulud incident](https://snyk.io/blog/sha1-hulud-npm-supply-chain-incident/) — Snyk's incident write-up. (summary from the issue)
- [Socket: Shai-Hulud strikes again](https://socket.dev/blog/shai-hulud-strikes-again-v2) — Socket's analysis of the second wave. (summary from the issue)
- [Aikido: Shai-Hulud hits Zapier and ENS packages](https://www.aikido.dev/blog/shai-hulud-strikes-again-hitting-zapier-ensdomains) — Aikido on affected packages from well-known orgs. (summary from the issue)
- [HelixGuard on the malicious Sha1-Hulud packages](https://helixguard.ai/blog/malicious-sha1hulud-2025-11-24) — Another analysis of the malicious packages. (summary from the issue)
- [Corridor Shai-Hulud 2.0 detector](https://corridor.dev/shai-check/) — Scans a `package.json` for affected packages. (summary from the issue)

### In brief

- [Node.js v20.19.6 (LTS)](https://nodejs.org/en/blog/release/v20.19.6) — Updates root certificates and OpenSSL and deprecates HTTP/2 priority signalling. (summary from the issue)
- [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) — The HTTP/2 spec that deprecated the original priority scheme. (summary from the issue)
- [TypeScript.fm on TypeScript 6 and 7](https://share.transistor.fm/s/ad05eae6) — Podcast with Daniel Rosenwasser and Jake Bailey on the upcoming releases. (summary from the issue)
- [Node.js's automated release process](https://bsky.app/profile/openjsf.org/post/3m633hsxh4k27) — A short OpenJS video on how Node releases are automated. (summary from the issue)

### Reading

- [An Experiment in Making TypeScript Immutable-by-Default](https://evanhahn.com/typescript-immutability-experiment/) — Testing whether TypeScript values can be made immutable by default. (summary from the issue)
- [A Comprehensive Guide to Error Handling in Node](https://www.honeybadger.io/blog/errors-nodejs/) — Covers handling errors across Node applications. (summary from the issue)

### Code and tools

- [Gluegun](https://github.com/infinitered/gluegun) — Toolkit for Node CLIs with templating, sub-commands, coloured output and argument parsing. (summary from the issue)
- [tshy](https://github.com/isaacs/tshy) — Builds hybrid ESM and CommonJS packages from TypeScript, now at 3.1. (summary from the issue)
- [Move on to ESM-only](https://antfu.me/posts/move-on-to-esm-only) — The case for dropping CommonJS instead of shipping hybrids. (summary from the issue)
- [Glob](https://github.com/isaacs/node-glob) — Shell-style file matching, one of the fastest JS implementations, now at 13. (summary from the issue)
- [is-online](https://github.com/sindresorhus/is-online) — Checks whether the internet is really reachable, now at 12.0. (summary from the issue)
- [open](https://github.com/sindresorhus/open) — Opens URLs, files and executables cross-platform, now at 11.0. (summary from the issue)
- [jsonld.js](https://github.com/digitalbazaar/jsonld.js) — JSON-LD processor and API implementation, now at 9.0. (summary from the issue)
- [JSON-LD](https://json-ld.org/) — The linked-data JSON format. (summary from the issue)
- [Prisma 7.0 release](https://github.com/prisma/prisma/releases/tag/7.0.0) — The Rust-free Prisma Client is now the default. (summary from the issue)
- [Mongoose 9.0 release](https://github.com/Automattic/mongoose/releases/tag/9.0.0) — New major of the MongoDB ODM. (summary from the issue)
- [exiftool-vendored.js](https://github.com/photostructure/exiftool-vendored.js) — Cross-platform access to ExifTool for photo metadata, now at 33.4. (summary from the issue)
- [Node File Trace](https://github.com/vercel/nft) — Finds the files an app needs to run, now at 1.1. (summary from the issue)
- [Link Preview JS](https://github.com/OP-Engineering/link-preview-js) — Extracts link previews from OpenGraph tags, now at 4.0. (summary from the issue)
- [node-redis 5.10 release](https://github.com/redis/node-redis/releases/tag/redis%405.10.0) — Redis/Valkey client adding new commands. (summary from the issue)
- [cron-schedule](https://github.com/P4sca1/cron-schedule) — Zero-dependency cron parser and scheduler, now at 6.0. (summary from the issue)
- [Wasp 0.19 release](https://github.com/wasp-lang/wasp/releases/tag/v0.19.0) — Rails-like framework on Node, React and Prisma. (summary from the issue)
- [pnpm](https://github.com/pnpm/pnpm) — Package manager, now at 10.23. (summary from the issue)

### Elsewhere in the ecosystem

- [Iterator Sequencing proposal](https://github.com/tc39/proposal-iterator-sequencing) — One of the proposals that advanced at the latest TC39 meeting. (summary from the issue)
- [Await dictionary of Promises proposal](https://github.com/tc39/proposal-await-dictionary/) — Awaiting an object of promises by key; advanced at TC39. (summary from the issue)
- [Joint Iteration proposal](https://github.com/tc39/proposal-joint-iteration) — Iterating several iterators together; advanced at TC39. (summary from the issue)
- [Iterator Join proposal](https://github.com/tc39/proposal-iterator-join) — Joining iterator values into a string; advanced at TC39. (summary from the issue)
- [Typed Array Find Within slides](https://docs.google.com/presentation/d/1RIhMpf4gY2wX0KZcmCUU6i9l9Ay7WBu0vY4vIsJUwTg/edit) — Presentation for a proposal to search within typed arrays. (summary from the issue)
- [Announcing Angular v21](https://blog.angular.dev/announcing-angular-v21-57946c34f14b) — Google's latest Angular release. (summary from the issue)
- [State of React 2025 survey](https://survey.devographics.com/en-US/survey/state-of-react/2025) — The annual React survey is open. (summary from the issue)
- [WebAssembly from the Ground Up](https://wasmgroundup.com/) — A book that builds a Wasm compiler in JavaScript, with a sample available. (summary from the issue)
- [AWS CodeCommit returns to general availability](https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability/) — AWS's Git hosting service is generally available again. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20.19.6 updates certs and OpenSSL, 24 now on Lambda, experimental config file option. · area: runtime
- [Corridor Shai-Hulud detector](https://corridor.dev/shai-check/) — Checks a package.json for packages hit by the worm. · area: security
- [tshy](https://github.com/isaacs/tshy) — TypeScript hybrid ESM/CJS builder; 3.1 released. · area: build-tooling
- [gluegun](https://github.com/infinitered/gluegun) — Toolkit for building CLIs. · area: cli-terminal
- [glob](https://github.com/isaacs/node-glob) — File matching with shell patterns; 13 released. · area: utilities
- [is-online](https://github.com/sindresorhus/is-online) — Internet connectivity check; 12.0 released. · area: http-networking
- [open](https://github.com/sindresorhus/open) — Opens URLs and files cross-platform; 11.0 released. · area: cli-terminal
- [jsonld](https://github.com/digitalbazaar/jsonld.js) — JSON-LD processor; 9.0 released. · area: data-validation
- [Prisma](https://github.com/prisma/prisma) — TypeScript ORM; 7.0 defaults to the Rust-free client. · area: databases-orms
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 9.0 released. · area: databases-orms
- [exiftool-vendored](https://github.com/photostructure/exiftool-vendored.js) — ExifTool wrapper for photo metadata; 33.4 released. · area: utilities
- [@vercel/nft](https://github.com/vercel/nft) — Node File Trace; 1.1 released. · area: build-tooling
- [link-preview-js](https://github.com/OP-Engineering/link-preview-js) — OpenGraph link previews; 4.0 released. · area: http-networking
- [redis](https://github.com/redis/node-redis) — node-redis client; 5.10 adds new commands. · area: databases-orms
- [cron-schedule](https://github.com/P4sca1/cron-schedule) — Cron parser and scheduler; 6.0 released. · area: utilities
- [Wasp](https://wasp-lang.dev/) — Full-stack framework on Node, React and Prisma; 0.19 released. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.23 released. · area: build-tooling
- [Angular](https://blog.angular.dev/announcing-angular-v21-57946c34f14b) — Frontend framework; v21 released. · area: frontend-ui
- [AWS CodeCommit](https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability/) — Managed Git hosting, generally available again. · area: devops-infra

## Worth learning next

- Hardening CI against install-script worms: `--ignore-scripts`, least-privilege tokens and isolated build runners.
- Upgrading to Prisma 7 and what the Rust-free client changes for deployment size and cold starts.
- Planning Lambda runtime upgrades to `nodejs24.x`.

## Source

- Issue on the web: https://nodeweekly.com/issues/602
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19abc2f92b715d19)
