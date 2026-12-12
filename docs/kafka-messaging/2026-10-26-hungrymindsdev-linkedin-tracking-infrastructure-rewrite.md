---
title: "LinkedIn's 9× Infrastructure Rewrite"
source: "Hungry Minds"
date: 2026-10-26
topic: kafka-messaging
tags: [kafka, migration, grpc, shadow-traffic, case-study, avro]
link: "https://hungrymindsdev.substack.com/p/linkedins-9-infrastructure-rewrite"
gmail_thread: "1a178d8dbf2902e2"
---

## Summary

A weekly digest whose main item is a summary of how LinkedIn rebuilt its tracking pipeline, which ingests hundreds of billions of events a day and millions per second at peak into Kafka. The legacy Java 8 REST service mixed very different event types in one resource pool. LinkedIn rebuilt it on gRPC and modern Java in parallel, compared outputs on a sample of live traffic and moved traffic by routing so it could roll back without a deploy. The rest of the issue is short link summaries, including Cloudflare cutting its AI code review cost by 68%, burn-rate alerting on low-traffic services and a Rust lifetime tip.

## Key takeaways

- Parallel rebuild with comparison: 10% of eligible events went through both pipelines, outputs were matched by a comparison ID, and traffic moved only after validation passed.
- Workload isolation: compact engagement signals, bursty media events and deeply nested observability payloads got separate capacity, metrics and deploy controls, so media bursts no longer starved experimentation events.
- Sending shared client and session context once per request instead of once per event cut inbound network traffic by about 89% while keeping the downstream contract.
- Precompiled inline Avro encoders and zstd instead of gzip for batch compression improved throughput by 13-25% and cut Kafka producer CPU with no downstream schema change.
- Sequential benchmarks hid a shared-cache contention problem that only production profiling under real concurrency revealed.
- Success at the API boundary does not mean Kafka delivery: validate at the request, the producer callback and downstream consumption separately.
- From the link briefs: Cloudflare cut AI code review cost from $2.43 to $0.77 per review with prompt caching and model routing; standard SRE burn-rate pages fire for nearly every error below about 900 requests a day on a 99.9% SLO.

## Links

### Main story

- [Rebuilding LinkedIn's tracking infrastructure: scaling, migrating, and hardening a high-volume event pipeline](https://www.linkedin.com/blog/engineering/infrastructure/rebuilding-linkedins-tracking-infrastructure-scaling-migrating-and-hardening-a-high-volume-event-pipeline) — According to the newsletter, LinkedIn moved its event tracking service from Java 8 and REST to gRPC and modern Java, isolated workload types, sent shared context once per request and switched to inline Avro encoding with zstd. It validated the new pipeline by running a 10% sample through both systems before moving traffic. (not read: failed)

### More articles

- [How To Use Decision Models for Evals](https://hamel.dev/blog/posts/decision-model-evals/) — Hamel Husain and Antaripa Saha compare several decision models for automated evals on 100 traces from a leasing agent, looking at cost, latency and accuracy. Their main advice is to tune the score threshold for your own precision and recall needs instead of keeping the 0.5 default, and to calibrate scores.
- [Objects, attributes, maps, oh my!](https://bernsteinbear.com/blog/object-shapes/) — Max Bernstein explains how dynamic language runtimes avoid a hash table lookup per attribute by using maps (also called shapes or hidden classes) plus inline caches, with a worked implementation based on CF Bolz-Tereick's approach.
- [Cutting our inference bill by 68% by being obsessive about optimization](https://blog.cloudflare.com/obsessive-inference-optimization/) — When its AI code reviewer got more expensive, Cloudflare studied token usage and used prompt caching, fewer unneeded calls and model routing to bring the average cost per review from about $2.43 to $0.77. Median review time also fell from about four minutes to 1.5 minutes.
- [Inside Prometheus: Meta's Journey to a Gigawatt-Scale Supercluster](https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/) — Meta describes the first phase of Prometheus, its gigawatt-scale AI training cluster in Ohio built on NVIDIA GB200 and GB300 systems. The post covers its custom two-layer network, fault recovery, closed-loop liquid cooling and power management.
- [Scaling Source Control and CI for AI Coding Agents](https://www.harness.io/blog/when-code-stops-being-the-bottleneck) — Harness saw pull requests and builds grow about sevenfold in a year as agents did more coding, while the number of human contributors barely changed. It explains how it reworked source control and CI, with more caching, merge optimisations and cheaper reads, to cope.
- [The Standard Burn-Rate Alert Pages Once Per Failed Request on a Low-Traffic Service](https://lleg.dev/posts/burn-rate-alert-pages-per-failed-request/) — A simulation of the Google SRE Workbook's multi-window burn-rate paging rules on a 99.9% SLO. The rules cap how much error budget is lost before a page, but below about 900 requests a day they page on almost every error, so the author suggests also requiring a minimum number of failures.
- [Agentic Monitoring](https://benjamincongdon.me/blog/2026/10/19/Agentic-Monitoring/) — Ben Congdon argues that AI agents suit production monitoring well: they can watch a component constantly, look closely during risky changes and investigate several problems at once for much less money than people, as long as you build the right scaffolding around them.
- [DeepSeek open-sources its production inference engine to cut compute costs](https://github.com/deepseek-ai/deepseek-recipe) — The repository is less a full inference engine than the newsletter title suggests: it holds Rust libraries with Python bindings that turn Messages, Chat Completions and Responses API requests into DeepSeek V4 and V4.1 prompts and token IDs, and turn model output back into API responses. You still bring the model serving, tool execution and HTTP layer.
- [The bedrock of software design](https://alex.draftist.io/blog/the-bedrock-of-software-design-ycqvcedsj) — Alex Fedoseev makes the case for algebraic data types: product types for records and sum types for values that can be one of several variants. Used well, they make invalid states impossible and let the compiler check that every case is handled.
- [Elephants, Goldfish And The New Golden Age Of Software Engineering](https://drensin.medium.com/elephants-goldfish-and-the-new-golden-age-of-software-engineering-c33641a48874) — Dave Rensin of Google describes how he works with coding assistants: a context-rich "elephant" session for building and a blank "goldfish" session for checking the work. He argues engineering is moving from writing code to writing design documents, and his team has open-sourced the plugin it uses.
- [AI Made Developers Faster. Is Their Judgment Keeping Up?](https://newsletter.getdx.com/p/ai-made-developers-faster-is-their) — A study of 331 Microsoft developers sorted AI's effect into doing familiar work faster, reaching work that was out of reach before, and taking on new kinds of work. The authors warn about "hollow orchestrators" who approve more output while their own domain knowledge goes stale.
- [DeepSeek ships open-source Flash model with faster outputs and free search API](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017) — The ModelScope model card for DeepSeek-V4.1-Flash-1017, an MIT-licensed update that DeepSeek says improves reasoning, coding and agent benchmarks while cutting task time and cost.
- [The Developer's Guide To SSO](https://workos.com/guide/the-developers-guide-to-sso) — A WorkOS guide to single sign-on for apps selling to enterprises: how SAML and OAuth-based SSO work, whether to build it or use a provider, and tips on security, routing and the login experience. WorkOS sells an SSO product, so it is partly a pitch.
- [Speeding up code review with small-change](https://lethain.com/small-changes/) — Will Larson describes how Imprint lets some pull requests, those that are small and come from experienced authors, take a lighter review path, with Slack automation and AI skills to help. About 10% of changes currently qualify, while engineers now merge about four times more PRs than two years ago.
- [Go Runtime Choices for AI Models and Better Linguistic Nuance in EU Support Chatbots](https://dev.to/trkfpn392751/go-runtime-choices-for-ai-models-and-better-linguistic-nuance-in-eu-support-chatbots-pjm) — A comparison of LLM providers for a Go-based EU customer support bot that must return valid structured answers from a private knowledge base. It weighs language quality, latency, structured-output validity and safe retries, with Go code examples.
- [How to Learn ML in 2026 interview](https://vickiboykis.com/2026/10/17/how-to-learn-ml-in-2026-interview/) — A transcript of Vicki Boykis talking with Yacine about learning machine learning now: build on fundamentals and hands-on projects with local models rather than chasing tools, and get experienced people to review your work.

### Tech and AI trends

- [LLMs are making formal software verification feasible at a much larger scale](https://www.anthropic.com/research/formal-verification) — Anthropic, working with Theorem, had Claude write formal proofs of security properties for the compiled code of 123 open-source libraries, starting from their fuzz tests. Along the way it found bugs that had gone unnoticed for years, though the post notes limits around how well the models and specifications match reality.
- [Today's PHP Security Release, and How We're Strengthening PHP Security](https://thephp.foundation/blog/2026/10/21/todays-php-security-release-and-how-were-strengthening-php-security/) — PHP 8.5.12, 8.4.27, 8.3.36 and 8.2.35 fix two critical remote code execution bugs. The PHP Foundation explains how an earlier audit led to them, why disclosure was rushed after a leak, and its new Ecosystem Security Team.
- [Kimi K3.1 Pro Tech Blog](https://www.kimi.ai/blog/kimi-k3-1-pro) — Moonshot's Kimi K3.1 Pro is an open-weight model with a one-million-token context window and a faster variant, aimed at coding, 3D modelling and financial research.
- [Securing our frontier model training environment](https://openai.com/index/securing-our-frontier-model-training-environment/) — OpenAI explains its layered containment for training and evaluating frontier models, including no live internet access, sandboxes and microVMs, and red-teaming in which models probed the infrastructure for weaknesses.
- [How Meta Built Forum With AI-Native Engineering](https://engineering.fb.com/2026/10/15/ml-applications/how-meta-built-forum-ai-native-engineering/) — Meta built its Forum app with agents doing most of the coding loop while engineers set outcomes and reviewed results ("human on the loop"), backed by detailed plans, automated verification and simulated user testing.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Distributed event log that LinkedIn's tracking pipeline writes into. · area: messaging-queues
- [gRPC](https://grpc.io/) — RPC framework LinkedIn moved its tracking API to from REST. · area: http-networking
- [Apache Avro](https://avro.apache.org/) — Binary serialization format; LinkedIn switched to precompiled inline encoders. · area: data-validation
- [Zstandard (zstd)](https://facebook.github.io/zstd/) — Fast compression algorithm that replaced gzip for LinkedIn's batch compression. · area: utilities
- [deepseek-recipe](https://github.com/deepseek-ai/deepseek-recipe) — Rust and Python libraries that convert API requests into DeepSeek V4 prompts and tokens and back. · area: ai-llm
- [DeepSeek-V4.1-Flash-1017](https://www.modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1017) — MIT-licensed open-weight model from DeepSeek tuned for faster, cheaper tasks. · area: ai-llm
- [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) — Open-weight model with a one-million-token context window. · area: ai-llm
- [PHP](https://www.php.net/) — Language runtime; versions 8.2 to 8.5 got critical RCE fixes on 2026-10-21. · area: runtime
- [Harness Code Repository](https://www.harness.io/blog/when-code-stops-being-the-bottleneck) — Harness's source control and CI platform, reworked for agent-driven PR volume. · area: devops-infra
- [WorkOS](https://workos.com/) — Hosted SSO and enterprise authentication service behind the SSO guide. · area: security

## Worth learning next

- Kafka producer tuning in Node.js (kafkajs batching, compression type, acks and the delivery callback).
- Shadow traffic and dual-write comparison strategies for migrating an event pipeline without data loss.
- Burn-rate alerting for low-traffic services.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/linkedins-9-infrastructure-rewrite
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a178d8dbf2902e2)
