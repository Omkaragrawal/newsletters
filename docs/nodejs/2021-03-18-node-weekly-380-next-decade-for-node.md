---
title: "Node Weekly #380: What does the next decade look like for Node?"
source: "Node Weekly"
date: 2021-03-18
topic: nodejs
tags: [node-weekly, nodejs-project, testing, api-documentation, feature-flags]
link: "https://nodeweekly.com/issues/380"
gmail_thread: "178466ebe9099787"
---

## Summary

The Node.js core team launches its Next 10 effort and survey to plan the project's next decade, Ghost 4.0 ships a new dashboard and memberships, and N|Solid adds worker thread monitoring. Tutorials cover debugging Jest tests at the terminal, a regex pitfall, keeping REST API docs current at Pipedrive and safe promise use, and the issue closes with a Q&A with Krasimir Tsonev about the Puppeteer test runner Miss Piggy.

## Key takeaways

- The Next 10 initiative asks the community which needs Node should prioritize over the next ten years, via a survey.
- Ghost 4.0, the Node-based publishing platform, adds a new dashboard, membership features and performance work.
- V8 9.0 was on the way.
- Pipedrive keeps REST API docs in sync by declaring OpenAPI schemas in code with ts-openapi and serving them with swagger-ui-express.
- Applying DRY to regular expressions by reusing them can introduce surprising bugs, so test shared patterns carefully.
- Unleash is an open source, Node-powered feature toggle service with clients in many languages.

## Links

- [Looking Towards the Next 10 Years of Node.js](https://nodejs.medium.com/next-10-years-of-node-js-understanding-the-needs-of-the-node-js-constituencies-2f95a1df6a6f) — The core team's Next 10 effort invites the community to shape Node's future and take its survey (summary from the issue)
- [Ghost 4.0: Popular Open Source Publishing Tool and CMS](https://ghost.org/changelog/4/) — Ghost's 4.0 changelog with a new dashboard, membership features, and frontend and performance improvements (summary from the issue)
- [Worker Threads Monitoring for Node.js Now in N|Solid](https://nodesource.com/blog/worker-threads-monitoring-for-node.js-in-NSolid) — NodeSource adds monitoring and observability for worker threads to N|Solid (summary from the issue)

### Quick bits

- [V8 9.0 is on the way](https://v8.dev/blog/v8-release-90) — V8's release post previewing version 9.0 (summary from the issue)
- [Source Karma](https://sourcekarma.vercel.app/) — A fun tool showing how people reacted to your GitHub issues (summary from the issue)

### Tutorials and stories

- [Seven Ways to Debug Jest Tests at the Terminal](https://pragmaticpineapple.com/7-ways-to-debug-jest-tests-in-terminal/) — Nikola Đuza covers nearly every way to debug a Jest test from the command line (summary from the issue)
- [A Regular Expression Surprise in JavaScript](https://blog.rebased.pl/2021/03/16/a-regular-expression-surprise-in-javascript.html) — Shows how reusing regexes for DRYness can cause unexpected bugs (summary from the issue)
- [Maintaining REST API Documentation with Node.js — Part I](https://medium.com/pipedrive-engineering/maintaining-rest-api-documentation-with-node-js-part-i-65e9700e3b30) — Pipedrive's approach using swagger-ui-express and a new ts-openapi component to declare schemas in Node (summary from the issue)
- [Lightweight Server-Side Rendering with Fastify and Preact](https://www.youtube.com/watch?v=p8_wOBU478w) — A video demo of an SSR setup with Fastify and Preact and its strong Lighthouse scores (summary from the issue)
- [Are You Using Promises and `async` / `await` Safely?](https://simonplend.com/are-you-using-promises-and-async-await-safely-in-node-js/) — Simon Plenderleith on using promises and async/await without unhandled errors in Node (summary from the issue)
- [Awesome Git Aliases](https://davidwalsh.name/awesome-git-aliases) — Simple Git aliases that speed up everyday work (summary from the issue)
- [How I Organize My `npm` Scripts](https://glebbahmutov.com/blog/organize-npm-scripts/) — Gleb Bahmutov explains a way to structure npm scripts (summary from the issue)

### Code and tools

- [probe-image-size 7.0: Get Image Dimensions Without Full Download](https://github.com/nodeca/probe-image-size) — Reads image dimensions from a URL or file for many formats without fetching the whole image (summary from the issue)
- [node-html-parser: Fast HTML Parser with Basic Element Query Support](https://github.com/taoqf/node-html-parser) — A performance-focused HTML parser for large files with basic element queries (summary from the issue)
- [Unleash: An Open Source Node Powered 'Feature Toggle' Service](https://github.com/Unleash/unleash) — A self-hosted feature toggle service with clients for Java, Go, Ruby, Python and .NET (summary from the issue)
- [Node.js Client for Google Cloud Speech](https://github.com/googleapis/nodejs-speech) — Node client for Google's speech-to-text service (summary from the issue)
- [parse-duration 0.5: Convert a Human Readable Duration to Milliseconds](https://github.com/jkroso/parse-duration) — Turns strings like "1h 20m" into milliseconds (summary from the issue)
- [readdirp: Recursive Version of `fs.readdir` with a Streaming API](https://github.com/paulmillr/readdirp) — Recursive directory reading with a streaming interface (summary from the issue)

### Q&A: Krasimir Tsonev

- [Miss Piggy](https://github.com/krasimir/miss-piggy) — Krasimir Tsonev describes Miss Piggy, a small declarative layer over Puppeteer for simulating users and checking pages, and a minimalist approach to code (summary from the issue)
- [Miss Piggy article](https://krasimirtsonev.com/blog/article/miss-piggy-puppeteer-test-runner) — The author's write-up introducing the Miss Piggy test runner (summary from the issue)

## Packages and tools

- [Ghost](https://github.com/TryGhost/Ghost) — Node-powered publishing platform and CMS; 4.0 released. · area: web-frameworks
- [N|Solid](https://nodesource.com/blog/worker-threads-monitoring-for-node.js-in-NSolid) — NodeSource runtime, now with worker thread monitoring. · area: observability
- [V8](https://v8.dev/blog/v8-release-90) — JavaScript engine; 9.0 upcoming. · area: runtime
- [Source Karma](https://sourcekarma.vercel.app/) — Shows reactions to your GitHub issues. · area: utilities
- [jest](https://www.npmjs.com/package/jest) — Test runner; seven terminal debugging approaches. · area: testing
- [swagger-ui-express](https://www.npmjs.com/package/swagger-ui-express) — Serves Swagger UI API docs from Express. · area: web-frameworks
- [preact](https://www.npmjs.com/package/preact) — Lightweight UI library used for SSR with Fastify. · area: frontend-ui
- [probe-image-size](https://github.com/nodeca/probe-image-size) — Image dimensions without full download; 7.0 released. · area: utilities
- [node-html-parser](https://github.com/taoqf/node-html-parser) — Fast HTML parser. · area: utilities
- [unleash](https://github.com/Unleash/unleash) — Open source feature toggle service. · area: devops-infra
- [@google-cloud/speech](https://github.com/googleapis/nodejs-speech) — Google Cloud speech-to-text client. · area: ai-llm
- [parse-duration](https://github.com/jkroso/parse-duration) — Human-readable durations to milliseconds; 0.5 released. · area: utilities
- [readdirp](https://github.com/paulmillr/readdirp) — Recursive readdir with streaming API. · area: utilities
- [miss-piggy](https://github.com/krasimir/miss-piggy) — Declarative test runner over Puppeteer. · area: testing

## Worth learning next

- Generate OpenAPI docs from route schemas so API docs never drift from code.
- Feature flags with Unleash for gradual rollouts in a Node backend.
- Debugging Jest with `--inspect-brk` and `--runInBand`.

## Source

- Issue on the web: https://nodeweekly.com/issues/380
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178466ebe9099787)
