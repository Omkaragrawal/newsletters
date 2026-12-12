---
title: "Node Weekly #619: Social engineering attacks target high-impact Node.js maintainers"
source: "Node Weekly"
date: 2026-04-09
topic: nodejs
tags: [node-weekly, supply-chain-security, npm-security, http-clients, audio, cli-tools]
link: "https://nodeweekly.com/issues/619"
gmail_thread: "19d7345525b187c4"
---

## Summary

The Axios team's post-mortem of its supply-chain compromise leads the issue, alongside a warning that attackers are actively trying to socially engineer high-impact Node.js maintainers. Node has also paused its security bug bounties after losing funding, npm trusted publishing adds CircleCI, and tsdown can now emit Node single executables. Tools this week include a full Web Audio API for Node, a 3.4MB text-to-speech model, ky 2.0, ESLint 10.2, Ink 7 and Undici 8.

## Key takeaways

- The Axios compromise came in through a malicious dependency and social engineering; maintainers of popular packages are being targeted directly, so treat unexpected contact and access requests with suspicion.
- Node's security bug bounty program is paused because Internet Bug Bounty funding is on hiatus; reports are still accepted, without payouts.
- npm trusted publishing (OIDC, no long-lived tokens) now works from CircleCI as well as GitHub Actions and GitLab.
- Awaiting a promise that never settles silently halts an async function; Inngest uses this deliberately to interrupt long workflows.
- ky 2.0 adds a `totalTimeout` across retries and `baseURL`; npm-check-updates 20 adds release cooldowns; Ink 7 needs Node 22+ and React 19.
- A package was found using postinstall to write files into Claude Code's config; ignoring install scripts by default closes that vector.

## Links

### Featured

- [A Post-Mortem of the Axios Compromise](https://github.com/axios/axios/issues/10636) — The Axios maintainers' detailed account of how a trojan arrived through a malicious dependency, helped by social engineering. (summary from the issue)
- [Attackers hunting high-impact Node.js maintainers](https://socket.dev/blog/attackers-hunting-high-impact-nodejs-maintainers) — Sarah Gooding reports ongoing social engineering attempts aimed at maintainers of widely used npm packages. (summary from the issue)
- [You Can't Cancel a Promise (Except Sometimes You Can)](https://www.inngest.com/blog/hanging-promises-for-control-flow) — Inngest explains how awaiting a never-resolving promise halts an async function, and how it uses this in production to stop long-running workflows. (summary from the issue)

### In brief

- [RFC: JSIR, a high-level IR for JavaScript](https://discourse.llvm.org/t/rfc-jsir-a-high-level-ir-for-javascript/90456) — Google's compilers team proposes an intermediate representation for JavaScript. (summary from the issue)
- [JSIR](https://github.com/google/jsir) — The tool Google already uses internally for JavaScript analysis and source-to-source transforms. (summary from the issue)
- [End of support for Node.js 20.x in the Azure SDK for JavaScript](https://devblogs.microsoft.com/azure-sdk/announcing-the-end-of-support-for-node-js-20-x-in-the-azure-sdk-for-javascript/) — Microsoft drops Node 20 support from its Azure JavaScript SDK. (summary from the issue)
- [npm trusted publishing now supports CircleCI](https://github.blog/changelog/2026-04-06-npm-trusted-publishing-now-supports-circleci/) — GitHub changelog: CircleCI joins the OIDC providers for token-free npm publishing. (summary from the issue)
- [A chat with the developers of npmx](https://www.igalia.com/chats/npmxyz) — A 50-minute conversation, with transcript, about the npmx registry browser. (summary from the issue)
- [npmx](https://npmx.dev/) — The increasingly popular alternative interface for browsing npm. (summary from the issue)
- [Node's Security Bug Bounty Program Paused Due to Loss of Funding](https://nodejs.org/en/blog/announcements/discontinuing-security-bug-bounties) — Node pauses bounties because the Internet Bug Bounty program is on hiatus, but still takes vulnerability reports. (summary from the issue)
- [tsdown executable option](https://tsdown.dev/options/exe) — tsdown docs for building standalone executables with Node's Single Executable Applications support. (summary from the issue)
- [Building a Runtime with QuickJS](https://healeycodes.com/building-a-runtime-with-quickjs) — Andrew Healey walks through building a small JavaScript runtime on QuickJS. (summary from the issue)

### Code and tools

- [web-audio-api](https://github.com/audiojs/web-audio-api) — Full Web Audio API for Node covering all 26 audio node types with a complete WPT pass rate, compatible with Tone.js. (summary from the issue)
- [TinyTTS](https://github.com/tronghieuit/tiny-tts) — Fast CPU-only English text-to-speech with a 3.4MB model for Node and Python. (summary from the issue)
- [Marked.js 18.0](https://marked.js.org/) — Bug-fix release of the fast Markdown compiler, now on TypeScript 6. (summary from the issue)
- [grammY](https://grammy.dev/) — Telegram bot framework; this release supports Bot API 9.6. (summary from the issue)
- [tokenu](https://github.com/lirantal/tokenu/) — A `du`-style CLI that counts tokens in files and directories, to check whether code fits an LLM context window. (summary from the issue)
- [ky 2.0](https://github.com/sindresorhus/ky/releases/tag/v2.0.0) — Fetch-based HTTP client release adding `totalTimeout` across retries and a `baseURL` option. (summary from the issue)
- [npm-check-updates 20.0](https://github.com/raineorshine/npm-check-updates/releases/tag/v20.0.0) — Dependency upgrader that respects semver policies and now supports release cooldowns. (summary from the issue)
- [ESLint 10.2](https://eslint.org/blog/2026/04/eslint-v10.2.0-released/) — Adds language-aware rules via `meta.languages` and understands `Temporal`. (summary from the issue)
- [Ink 7.0](https://github.com/vadimdemedes/ink/releases/tag/v7.0.0) — React-based CLI/TUI framework moves to React 19, needs Node 22+, and adds new hooks. (summary from the issue)
- [content-disposition 1.1](https://github.com/jshttp/content-disposition) — Creates and parses HTTP `Content-Disposition` headers. (summary from the issue)
- [Orange ORM 5.3](https://github.com/alfateam/orange-orm) — Node and TypeScript ORM, now with MariaDB support. (summary from the issue)
- [Axios 1.15.0](https://github.com/axios/axios) — HTTP client release adding Bun and Deno support. (summary from the issue)
- [RedisSMQ 10.0](https://github.com/weyoss/redis-smq) — Simple Redis-backed message queue for Node. (summary from the issue)
- [node-ical 0.26.0](https://github.com/jens-maus/node-ical) — iCalendar/ICS (RFC 5545) parser. (summary from the issue)
- [Undici 8.0](https://github.com/nodejs/undici/releases) — Node's from-scratch HTTP/1.1 client, which powers `fetch`, reaches v8. (summary from the issue)
- [pnpm v11.0 Beta 8](https://github.com/pnpm/pnpm) — Another beta on the way to pnpm 11. (summary from the issue)

### Elsewhere in the ecosystem

- [What To Know in JavaScript (2026 Edition)](https://frontendmasters.com/blog/what-to-know-in-javascript-2026-edition/) — Chris Coyier surveys new language features and the state of runtimes and build tools. (summary from the issue)
- [PSA: npm package using postinstall to inject files into Claude Code's config](https://www.reddit.com/r/node/comments/1sapgun/psa_npm_package_using_postinstall_to_inject/) — A Reddit thread about a package whose postinstall script copied Markdown into Claude Code's configuration, a likely-benign but abusable vector. (summary from the issue)
- [npm ignore-scripts best practices](https://www.nodejs-security.com/blog/npm-ignore-scripts-best-practices-as-security-mitigation-for-malicious-packages) — Guidance on disabling install scripts to mitigate malicious packages. (summary from the issue)
- [pnpm supply chain security](https://pnpm.io/supply-chain-security) — pnpm's docs on its supply-chain protections. (summary from the issue)
- [JSHeroes](https://jsheroes.io/) — The JavaScript conference in Romania returns May 14-15. (summary from the issue)
- [Moving Railway's frontend off Next.js](https://blog.railway.com/p/moving-railways-frontend-off-nextjs) — Railway explains replacing Next.js with Vite and TanStack Router. (summary from the issue)
- [Puru](https://github.com/dmop/puru) — Go-style, channel-inspired concurrency for Node and Bun. (summary from the issue)

## Packages and tools

- [axios](https://github.com/axios/axios) — HTTP client; compromised via a malicious dependency, and 1.15.0 adds Bun and Deno support. · area: http-networking
- [JSIR](https://github.com/google/jsir) — Google's high-level IR tool for JavaScript analysis and transforms. · area: build-tooling
- [Azure SDK for JavaScript](https://devblogs.microsoft.com/azure-sdk/announcing-the-end-of-support-for-node-js-20-x-in-the-azure-sdk-for-javascript/) — Microsoft's Azure client libraries, dropping Node 20. · area: devops-infra
- [npmx](https://npmx.dev/) — Alternative npm registry browser. · area: build-tooling
- [tsdown](https://tsdown.dev/options/exe) — Library bundler; can now build Node single executables. · area: build-tooling
- [QuickJS](https://healeycodes.com/building-a-runtime-with-quickjs) — Small embeddable JavaScript engine used to build a runtime. · area: runtime
- [web-audio-api](https://github.com/audiojs/web-audio-api) — Web Audio API implementation for Node. · area: utilities
- [Tone.js](https://www.npmjs.com/package/tone) — Web audio framework that works with web-audio-api in Node. · area: utilities
- [tiny-tts](https://github.com/tronghieuit/tiny-tts) — Tiny CPU text-to-speech model for Node and Python. · area: ai-llm
- [marked](https://marked.js.org/) — Markdown compiler; 18.0 is a bug-fix release on TypeScript 6. · area: utilities
- [grammY](https://grammy.dev/) — Telegram bot framework; supports Bot API 9.6. · area: utilities
- [tokenu](https://github.com/lirantal/tokenu/) — CLI counting LLM tokens in files. · area: ai-llm
- [ky](https://github.com/sindresorhus/ky/releases/tag/v2.0.0) — Fetch-based HTTP client; 2.0 adds `totalTimeout` and `baseURL`. · area: http-networking
- [npm-check-updates](https://github.com/raineorshine/npm-check-updates/releases/tag/v20.0.0) — Dependency upgrader; 20.0 adds cooldowns. · area: build-tooling
- [eslint](https://eslint.org/blog/2026/04/eslint-v10.2.0-released/) — Linter; 10.2 adds `meta.languages` and Temporal support. · area: build-tooling
- [ink](https://github.com/vadimdemedes/ink/releases/tag/v7.0.0) — React for CLIs; 7.0 needs Node 22+ and React 19. · area: cli-terminal
- [content-disposition](https://github.com/jshttp/content-disposition) — `Content-Disposition` header utility; 1.1 released. · area: http-networking
- [orange-orm](https://github.com/alfateam/orange-orm) — ORM for Node and TypeScript; 5.3 adds MariaDB. · area: databases-orms
- [redis-smq](https://github.com/weyoss/redis-smq) — Redis message queue; 10.0 released. · area: messaging-queues
- [node-ical](https://github.com/jens-maus/node-ical) — ICS parser; 0.26.0 released. · area: utilities
- [undici](https://github.com/nodejs/undici/releases) — Node's HTTP client; 8.0 released. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; v11 beta 8. · area: build-tooling
- [Puru](https://github.com/dmop/puru) — Go-style concurrency for Node and Bun. · area: utilities

## Worth learning next

- npm trusted publishing with OIDC, and removing long-lived npm tokens from CI.
- Hardening maintainer accounts: phishing-resistant 2FA and handling unsolicited collaboration offers.
- Undici 8 and what changed for `fetch` in Node backends.

## Source

- Issue on the web: https://nodeweekly.com/issues/619
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d7345525b187c4)
