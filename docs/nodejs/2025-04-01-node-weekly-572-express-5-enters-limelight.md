---
title: "Node Weekly #572: Express 5.x enters the limelight"
source: "Node Weekly"
date: 2025-04-01
topic: nodejs
tags: [node-weekly, express, v8, nodejs-releases, supply-chain-security, mcp]
link: "https://nodeweekly.com/issues/572"
gmail_thread: "195f257e82eae4d2"
---

## Summary

Express 5.1 is out and Express 5 is now the `latest` tag on npm, so plain `npm install express` gets v5 and upgrades need care. The V8 team explains why it is moving away from the Sea of Nodes design in Turbofan, and Node 18 gets its final release before end of life. The issue also covers a CI infrastructure incident at Node, npm malware that patches local packages with a reverse shell, Playwright MCP and Neutralinojs 6.

## Key takeaways

- Express 5.1 makes v5 the default install; read the migration guide (path syntax, removed methods, promise support) before upgrading.
- Node 18.20.8 is the last v18 release, with OpenSSL and root certificate updates; move to Node 20 or 22.
- Node restricted access to its test CI infrastructure after an undisclosed vulnerability; a full report is to follow.
- ReversingLabs found npm malware that infects locally installed legitimate packages with a reverse shell, so reinstalling clean isn't enough if `node_modules` was modified.
- Playwright MCP lets LLM agents such as Claude Code and Cursor drive real browser pages.
- Neutralinojs 6.0 uses the system's browser engine rather than bundling Chromium, as a lighter Electron alternative.

## Links

### Featured

- [Express 5.1: Express 5 Finally Becomes the 'Latest' Release](https://expressjs.com/2025/03/31/v5-1-latest-release.html) — Express 5.x becomes npm `latest` with 5.1 (summary from the issue)
- [Migrating to Express 5](https://expressjs.com/en/guide/migrating-5.html) — The official migration guide from v4 (summary from the issue)
- [Express 5.0 release](https://expressjs.com/2024/10/15/v5-release.html) — The original v5 announcement (summary from the issue)
- [Express security audit](https://expressjs.com/2024/10/22/security-audit-milestone-achievement.html) — The completed security audit of Express (summary from the issue)
- [Wes Todd's Reddit comment](https://www.reddit.com/r/node/comments/1jo4jzf/express_v510_is_latest/mkqce0b/) — A maintainer's candid comment on the project's history (summary from the issue)
- [Land Ahoy: Leaving the Sea of Nodes](https://v8.dev/blog/leaving-the-sea-of-nodes) — Darius Mercadier on the limits of Turbofan's Sea of Nodes IR and V8's move away from it (summary from the issue)

### In brief

- [Node v18.20.8 (LTS)](https://nodejs.org/en/blog/release/v18.20.8) — Final v18 release with OpenSSL and root cert updates before EOL (summary from the issue)
- [March 2025 CI incident](https://nodejs.org/en/blog/vulnerability/march-2025-ci-incident) — Node restricted access to its test CI after a vulnerability (summary from the issue)

### Articles

- [Malware Found on npm Infecting Local Package with Reverse Shell](https://www.reversinglabs.com/blog/malicious-npm-patch-delivers-reverse-shell) — ReversingLabs on malicious packages that patch other installed packages (summary from the issue)
- [5 GitHub Actions Every Maintainer Needs to Know](https://github.blog/open-source/maintainers/5-github-actions-every-maintainer-needs-to-know/) — GitHub's picks of Actions for open source maintainers (summary from the issue)
- [How to Set Up TypeScript with Node.js and Express](https://blog.logrocket.com/express-typescript-node/) — Aman Mittal's setup walkthrough (summary from the issue)

### Code and tools

- [Teable](https://teable.io/) — Open source Airtable alternative on Postgres, built with NestJS (summary from the issue)
- [Teable GitHub repo](https://github.com/teableio/teable) — Source for Teable (summary from the issue)
- [Nōdo](https://github.com/mtgrosser/nodo) — Call Node.js functions from Ruby over Unix-socket IPC (summary from the issue)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) — Lets LLM agents interact with web pages via Playwright (summary from the issue)
- [Neutralinojs 6.0 release notes](https://neutralino.js.org/docs/release-notes/framework/#v600) — Lightweight desktop framework using the installed browser engine (summary from the issue)
- [zx 8.5 release](https://github.com/google/zx/releases/tag/8.5.0) — Google's shell scripting tool (summary from the issue)
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs via llama.cpp; 3.7 (summary from the issue)
- [Axios](https://github.com/axios/axios) — Promise-based HTTP client; 0.30 (summary from the issue)
- [Fastify](https://github.com/fastify/fastify) — Fast, low-overhead web framework; 5.2.2 (summary from the issue)
- [serve-static 2.2 release](https://github.com/expressjs/serve-static/releases/tag/v2.2.0) — Static file serving middleware (summary from the issue)
- [Verdaccio](https://github.com/verdaccio/verdaccio) — Private proxy npm registry; 6.1 (summary from the issue)
- [pnpm 10.7 release](https://github.com/pnpm/pnpm/releases/tag/v10.7.0) — Package manager release (summary from the issue)
- [Babel 7.27.0](https://babeljs.io/blog/2025/03/24/7.27.0) — Babel release post (summary from the issue)

### Elsewhere in JavaScript

- [The State of Vue.js Report 2025](https://www.monterail.com/stateofvue) — Survey write-up with interviews with Evan You and Nuxt core members (summary from the issue)
- [Google Gemini canvas](https://gemini.google.com/app) — Gemini's canvas mode can now generate HTML, JS and React components (summary from the issue)
- [ls-lint v2.3.0](https://ls-lint.org/blog/announcements/v2.3.0.html) — Linter for file and directory names (summary from the issue)
- [Incomplete JSON pretty printer](https://simonwillison.net/2025/Mar/28/incomplete-json-pretty-printer/) — Simon Willison's tool for visualizing partial JSON (summary from the issue)

## Packages and tools

- [express](https://expressjs.com/) — Web framework; 5.1 becomes npm latest. · area: web-frameworks
- [V8](https://v8.dev/) — JavaScript engine moving Turbofan off Sea of Nodes. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; final v18 release 18.20.8. · area: runtime
- [Teable](https://github.com/teableio/teable) — Airtable alternative on Postgres. · area: databases-orms
- [nodo](https://github.com/mtgrosser/nodo) — Ruby-to-Node bridge. · area: utilities
- [@playwright/mcp](https://github.com/microsoft/playwright-mcp) — MCP server for browser automation. · area: ai-llm
- [Neutralinojs](https://neutralino.js.org/) — Lightweight desktop apps; 6.0. · area: frontend-ui
- [zx](https://github.com/google/zx) — Shell scripting; 8.5. · area: cli-terminal
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs; 3.7. · area: ai-llm
- [axios](https://github.com/axios/axios) — HTTP client; 0.30. · area: http-networking
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.2.2. · area: web-frameworks
- [serve-static](https://github.com/expressjs/serve-static) — Static files middleware; 2.2. · area: web-frameworks
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private registry; 6.1. · area: devops-infra
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.7. · area: build-tooling
- [Babel](https://babeljs.io/) — JavaScript compiler; 7.27. · area: build-tooling
- [ls-lint](https://ls-lint.org/) — File and directory name linter; 2.3. · area: build-tooling

## Worth learning next

- Work through the Express 5 migration guide on a real service (path-to-regexp changes, async error handling).
- How V8's tiers (Ignition, Sparkplug, Maglev, Turbofan/Turboshaft) fit together.
- Detecting tampered `node_modules` in CI (integrity checks, clean installs from lockfiles).

## Source

- Issue on the web: https://nodeweekly.com/issues/572
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/195f257e82eae4d2)
