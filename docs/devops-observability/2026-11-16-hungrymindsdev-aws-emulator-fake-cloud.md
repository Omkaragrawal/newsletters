---
title: "AWS built a fake cloud to test real code"
source: "Hungry Minds"
date: 2026-11-16
topic: devops-observability
tags: [testing, aws, simulation, coding-agents, postgres, nodejs]
link: "https://hungrymindsdev.substack.com/p/aws-built-a-fake-cloud-to-test-real"
gmail_thread: "1a1e533533dc8749"
---

## Summary

A weekly digest led by AWS's account of building AWS Emulator, a local offline emulator of 200+ services written and tested by agents. It traces the idea back to Amazon simulating its Alf lock service with fault injection and TLA+, and argues that agent feedback loops are only as good as the behaviour tests they can observe. Shorter items cover vector index updates, a Next.js SSR memory leak, Shopify replacing Redis with MySQL for inventory reservations, Postgres migrations that lock production, and the new GraphQL over HTTP spec.

## Key takeaways

- AWS Emulator starts from public service API models; agents write fidelity tests from customer scenarios, validate them against real AWS, then build the emulator to pass them (e.g. SQS visibility timeout behaviour).
- Simulation finds ordering and concurrency bugs that real-cluster tests cannot reproduce on demand, but the model must still be checked against the real system.
- Updating vectors in an HNSW index adds graph maintenance and write-performance costs that static benchmarks hide.
- A Next.js SSR leak came from react-query timers retaining requests via AsyncLocalStorage; fixing server-side cache config cut pod memory from about 4.8 to 1.2 GiB.
- Promise.allSettled keeps partial results from independent calls; still check HTTP status on fulfilled fetches.
- The first GraphQL over HTTP specification defines transport behaviour and a response media type.

## Links

### Software engineering articles

- [AWS Emulator and the engineer's job when agents write the code](https://www.allthingsdistributed.com/2026/11/aws-emulator-and-the-engineers-job-when-agents-write-the-code.html) — Swami Sivasubramanian, writing on Werner Vogels' blog, links AWS Emulator back to how Amazon tested its Paxos-based Alf lock service in a simulation with injected faults. Agents now generate fidelity tests from public API models and customer scenarios, check them against real AWS, and then build the local emulator of 200+ services to pass them.
- [Updating a vector database is no simple thing](https://softwaredoug.com/blog/2026/08/18/update-graph-vector-db.html) — Doug Turnbull explains why changing vectors in an HNSW graph is hard: deletes are usually tombstoned, which leaves gaps in graph navigation, and Lucene, Vespa and Weaviate each handle updates differently. He advises shadow-testing an index with real production traffic rather than trusting static benchmarks.
- [Quality Assurance Agent: Reimagining Software Quality with AI-Driven Autonomous Testing](https://linkedin.com/blog/engineering/ai/qa-agent-reimagining-software-quality-with-ai-driven-autonomous-testing) — According to the newsletter, LinkedIn built a QA agent that uses visual models to move through web and mobile flows, and the team says it has found more than 200 valid bugs. (not read: failed)
- [How we cut Next.js memory from ~5GB to ~1GB: the react-query timer holding every SSR request](https://rohitpotato.xyz/thoughts/ssr-requests-still-alive) — An engineer at Zepto traced a Next.js SSR memory leak to react-query v3 cache timers that kept each server-rendered request alive through AsyncLocalStorage. Setting an infinite cacheTime on the server-side QueryClient cut pod memory from about 4.8 GiB to 1.2 GiB.
- [Fact-Checking at Scale: Building a More Accurate and Efficient Synopsis Factuality System](https://netflixtechblog.com/fact-checking-at-scale-building-a-more-accurate-and-efficient-synopsis-factuality-system-d7d85859d808) — Netflix checks show synopses with a cascade of specialised LLM judges, gated by confidence so that only uncertain cases go to the more expensive checks. It catches both wrong facts and misleading implications, and Netflix reports a 52.4% cost reduction with better recall.
- [A Month of Dev Work in 90 Minutes With Arjay McCandless](https://alifeengineered.substack.com/p/a-month-of-dev-work-in-90-minutes) — A podcast-style session where Arjay McCandless builds and deploys a full-stack AWS app with Claude Code in about 90 minutes. He talks through the verification steps he still does himself before anything goes live.
- [How We Built TLX: A Hardware-Native GPU Compiler for Production ML at Scale](https://engineering.fb.com/2026/11/10/open-source/tlx-a-hardware-native-gpu-compiler-for-production-ml) — Meta's Triton Low-Level Extensions add low-level GPU controls, such as warp-group and memory orchestration, on top of Triton's programming model. The aim is near hand-tuned kernel performance for production ML without leaving Triton.

### More articles

- [We replaced Redis with MySQL for inventory reservations, and it scaled](https://shopify.engineering/scaling-inventory-reservations) — Shopify moved inventory reservations from Redis to MySQL 8, using SKIP LOCKED, composite primary keys and careful isolation levels. It found that database connection usage, not raw query speed, was the real bottleneck.
- [Scaling Jira to ~6M Versions](https://www.atlassian.com/blog/jira/scaling-jira-to-6m-versions) — Atlassian fixed slow searches on a Jira instance with about six million versions by scoping queries to the project, which took resolution from roughly 30 seconds to 92 ms. Chunked, parallel batching handled the remaining bulk work.
- [Hiring Junior Engineers](https://eng.lyft.com/hiring-junior-engineers-1edc53e0fd5f) — Lyft explains why it still hires junior engineers and what it looks for in them: a learning mindset, curiosity and good judgment rather than a long list of skills.
- [Modern Web Guidance 1.0: The web platform expertise your coding agent is missing](https://developer.chrome.com/blog/modern-web-guidance-v1) — The Chrome team released skills and browser compatibility data that coding agents can load to write modern web platform code. It includes a workflow that scans a codebase for safe upgrades and an npx installer, and Firefox and Edge have now joined the project.
- [Modern CSS Might Make Your Front-End More Complex](https://www.smashingmagazine.com/2026/11/modern-css-might-make-your-front-end-more-complex/) — Gabriel Shoyombo warns that swapping JavaScript for new CSS features can simplify one component while making the whole app harder to reason about when logic is split between CSS and JS. He ends with a checklist on ownership, scope and performance to run before such a migration.
- [How to make technical decisions more objectively](https://bencane.com/posts/2026-11-11-objective-decision-making/) — Benjamin Cane suggests ways to keep personal bias out of technical choices: look for the flaws in your favourite option, build the strongest case for the alternatives, run what-if scenarios and write down the requirements and trade-offs.
- [5 Postgres Migrations That Work Fine in Dev and Lock Up Production](https://thetshaped.dev/p/postgres-schema-migrations-lock-queue-zero-downtime-alter-table) — Petar Ivanov shows how a fast ALTER TABLE can still stall every query because of the Postgres lock queue. The safe versions split changes into expand, validate and contract steps, run backfills as separate jobs, use CREATE INDEX CONCURRENTLY and set lock_timeout and statement_timeout.
- [Hide your slop PR descriptions behind details and summary](https://simonwillison.net/2026/Nov/9/details-summary/) — Simon Willison suggests putting long agent-written PR descriptions inside an HTML details element, with a short human-written summary on top that reviewers can read first.

### Tech and AI trends

- [Announcing the GraphQL over HTTP Specification](https://graphql.org/blog/2026-11-12-announcing-the-graphql-over-http-spec/) — The first GraphQL over HTTP spec defines the application/graphql-response+json media type, which HTTP status codes to use, and the usual URL and method conventions. Future work covers the proposed QUERY verb, persisted documents and batching.
- [Gemini 4 Carbon is now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) — Google released Gemini 4 Carbon to developers and users, aimed at hard coding, security and science tasks and long-running agent work. It adds a /swarm tool for coordinating several agents.
- [Anthropic ships Claude Fable 5.2, 30% faster and cheaper than before](https://www.anthropic.com/claude-fable-and-mythos-5-2) — Anthropic's Fable 5.2 targets hard coding and technical work, and Mythos 5.2 focuses on cybersecurity. Both are described as faster and cheaper than the previous versions.
- [Anthropic ships Claude Whiteboards, Sheets, and Data tools for teams](https://claude.com/resources/articles/more-ways-to-work-with-claude-sheets-whiteboards-and-interactive-connectors) — Anthropic added Claude Sheets, Whiteboards and Data for shared work, plus interactive connectors that show partner apps inside Claude.
- [Grok Bot 1.0 ships AI teammates that join Slack, Teams, and meetings](https://grok.com/news/grok-bot-1-0) — xAI's Grok Bot 1.0 can be shared by a team in Slack and Microsoft Teams, picks up team preferences, and can start follow-up work without being asked.
- [OpenCode ships browser control so your coding agent uses your real tabs and logins](https://opencode.ai/product/browse) — OpenCode Browse pairs a Chromium extension with an MCP server so agents can read, click and take screenshots in your own browser tabs, and hand logins and two-factor steps back to you.

## Packages and tools

- [AWS Emulator](https://www.allthingsdistributed.com/2026/11/aws-emulator-and-the-engineers-job-when-agents-write-the-code.html) — Local, offline emulator of 200+ AWS services built from public API models and fidelity tests. · area: testing
- [LocalStack](https://www.localstack.cloud/) — Long-standing local AWS cloud emulator, the obvious point of comparison for AWS Emulator. · area: testing
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html) — Formal specification language Amazon used to reason about the Alf lock service. · area: testing
- [react-query](https://www.npmjs.com/package/react-query) — Data-fetching cache for React (v3) whose server-side cache timers caused the Next.js SSR leak. · area: frontend-ui
- [@tanstack/react-query](https://www.npmjs.com/package/@tanstack/react-query) — Current package name of React Query (v4 and later). · area: frontend-ui
- [next](https://www.npmjs.com/package/next) — Next.js React framework with server-side rendering. · area: web-frameworks
- [Apache Lucene](https://lucene.apache.org/) — Search library with an HNSW vector index, one of the engines compared on vector updates. · area: databases-orms
- [Vespa](https://vespa.ai/) — Search and vector engine, compared on how it handles vector updates. · area: databases-orms
- [Weaviate](https://weaviate.io/) — Vector database, compared on how it handles vector updates. · area: databases-orms
- [Triton](https://github.com/triton-lang/triton) — Language and compiler for GPU kernels that Meta's TLX extends. · area: ai-llm
- [MySQL](https://www.mysql.com/) — Relational database Shopify now uses for inventory reservations with SKIP LOCKED. · area: databases-orms
- [Redis](https://redis.io/) — In-memory store that Shopify moved inventory reservations away from. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org/) — Database whose lock queue makes some schema migrations dangerous on large tables. · area: databases-orms
- [modern-web-guidance](https://www.npmjs.com/package/modern-web-guidance) — Skills and browser compatibility data for coding agents, installed with npx modern-web-guidance install. · area: frontend-ui
- [GraphQL over HTTP](https://graphql.org/blog/2026-11-12-announcing-the-graphql-over-http-spec/) — Specification for serving GraphQL over HTTP with a dedicated response media type. · area: http-networking
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, used to build the app in the 90-minute session. · area: ai-llm
- [OpenCode Browse](https://opencode.ai/product/browse) — Browser extension plus MCP server that lets coding agents use your real browser. · area: ai-llm

## Worth learning next

- Local AWS emulation for Node.js integration tests (and how it compares with LocalStack).
- Heap snapshot analysis in Node.js to find leaks tied to timers and AsyncLocalStorage.
- Safe Postgres migrations: lock queues, CONCURRENTLY, and lock_timeout.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/aws-built-a-fake-cloud-to-test-real
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e533533dc8749)
