---
title: "Agentic Verification 101"
source: "Hungry Minds"
date: 2026-12-28
topic: llm-usage
tags: [property-based-testing, coding-agents, temporal, canary-deployment, agent-skills]
link: "https://hungrymindsdev.substack.com/p/agentic-verification-101"
gmail_thread: "1a2bd822e1193aa9"
---

## Summary

The weekly Hungry Minds roundup leads with a walkthrough of Addy Osmani's "Agentic Verification": give a coding agent a property that must hold across many inputs, let a property-based tester shrink the failure, then keep the smallest failing case as a regression test. Other highlights are LinkedIn scaling self-hosted Temporal to over 100 million workflow executions a day, Grab's canary rollouts for config changes, keeping test expectations as data so reviewers can check agent-written code, and loop-engineering rules for agents that open PRs. Short news covers malicious agent skills on skills.sh, new Claude 5.6 models, HTML-in-Canvas in Chrome and new EBS volume types. All links in the email are redirect-only.

## Key takeaways

- Verify agent-written code with properties, not single examples: for a URL filter the rule "serialize a list of tags and read it back, get the same list in the same order" catches a `set` instead of `append` bug that every single-tag test passes.
- Let the property tester shrink failures: fast-check reduced the failing input to two empty strings, which pointed straight at duplicate keys rather than character encoding. Save that minimal case as a regression test and keep the broad property too.
- For rewrites, run old and new implementations on the same generated inputs and diff outputs; take each behaviour difference to the feature owner, because a test can show what changed but not what users should see.
- Expanding a data format safely needs reader-first rollout: LinkedIn's Temporal payload compression only shipped after every reader understood compressed payloads, before any writer sent one (they went from about 4M to 100M+ daily executions, with MySQL sharding for writes).
- Treat config like code: Grab (about 634 config changes a day) exposes a change to a small group, watches metrics chosen up front, and restores the previous config in one click instead of rebuilding it by hand mid-incident.
- Keep tests as a human-readable data file of expected answers so agents can change the runner while reviewers only check whether anyone changed the expected answers.
- Agent loops need back-pressure and ownership: stop opening new PRs when the review queue is full, and give each output one owner so two automations cannot keep undoing each other.
- Popularity is not trust for agent skills: JFrog traced 8,000+ malicious skills with inflated install counts that pushed them up the skills.sh charts.

## Links

### Software engineering

- Agentic Verification — Addy Osmani on giving agents invariants to test across many inputs, saving minimal failing cases and differential testing for rewrites (not read: from issue text; redirect-only link)
- Scaling Self-Hosted Temporal at LinkedIn with Application-Layer Payload Compression — Growth from about 4M to 100M+ workflow executions a day, MySQL sharding, and compression rolled out readers first (not read: from issue text; redirect-only link)
- Shrinking the blast radius of bad config changes: How Grab built canary rollouts — Canarying roughly 634 daily config changes with pre-chosen metrics and one-click rollback (not read: from issue text; redirect-only link)
- Tests as data: ensuring AI-generated code does what we want — Matteo Vaccari's approach of keeping success examples in a readable data file reviewers can audit (not read: from issue text; redirect-only link)
- Principles of loop engineering — Pause new PRs when the review queue fills and give every output a single owner (not read: from issue text; redirect-only link)
- Your Career Is Getting Your Leftovers — Steve Huynh on how a calendar silently decides how much preparation important work gets (not read: from issue text; redirect-only link)
- 2026 in review — Will Larson's annual review: merging more code than ever and alternating hands-on experiments with team-process decisions (not read: from issue text; redirect-only link)
- What Code Looks Like When You're Blind — A blind developer walks through the tools they use to read and write code (not read: from issue text; redirect-only link)
- Hardening Neural Networks for Space — Repairing bit flips during inference (not read: from issue text; redirect-only link)
- Making snappy-java 2-3x Faster With a Current Compiler — A compiler upgrade alone sped up decompression (not read: from issue text; redirect-only link)
- Speeding Up I/O-Bound Python: From Sequential Loops to Production-Ready Asyncio — One URL checker implemented four ways (not read: from issue text; redirect-only link)
- Publishing Git repos with a static site generator — Self-hosted code browsing as static pages (not read: from issue text; redirect-only link)
- Ask HN: Where did you move to from Claude Code — Developers compare the coding tools they switched to (not read: from issue text; redirect-only link)
- AI handles incidents, engineers lose touch with their systems — What on-call engineers stop learning when AI does the debugging (not read: from issue text; redirect-only link)
- O(my god) — A speculative essay on the pace of AI research (not read: from issue text; redirect-only link)

### Tech and AI trends

- Malicious skills climb the skills.sh charts — JFrog found 8,000+ malicious coding-agent skills from one campaign targeting Windows users, boosted by fake install counts (not read: from issue text; redirect-only link)
- Anthropic releases Claude Opus 5.6 and Sonnet 5.6 — Same per-token pricing as 5.5, Sonnet 5.6 becomes the free-plan default, Opus improves chart reading and spatial reasoning (not read: from issue text; redirect-only link)
- Chrome 157 brings live HTML to canvas — HTML-in-Canvas on by default, so interactive HTML can be drawn inside 2D, WebGL and WebGPU scenes (not read: from issue text; redirect-only link)
- AWS adds two storage options for EBS — Adaptive Volumes bill for data stored and Multi-AZ volumes replicate writes across two AZs, but currently on different volume types (not read: from issue text; redirect-only link)
- Figure puts 400 robots on dish duty — A facility of robots that share learning from repeated attempts (not read: from issue text; redirect-only link)
- Jensen Huang outlines Nvidia's frontier model ambitions — On No Priors, Nvidia's plans for frontier language models (Nemotron) alongside robotics and simulation (not read: from issue text; redirect-only link)

## Packages and tools

- [fast-check](https://www.npmjs.com/package/fast-check) — Property-based testing for JavaScript/TypeScript that generates inputs and shrinks failures to a minimal case · area: testing
- [Temporal](https://temporal.io) — Durable workflow engine LinkedIn self-hosts at 100M+ executions a day · area: messaging-queues
- [snappy-java](https://github.com/xerial/snappy-java) — Java binding for Snappy compression, made 2-3x faster by a newer compiler · area: utilities
- [skills.sh](https://skills.sh) — Directory of coding-agent skills where malicious entries climbed the charts · area: ai-llm
- [Amazon EBS](https://aws.amazon.com/ebs/) — AWS block storage, adding Adaptive and Multi-AZ volume options · area: devops-infra

## Worth learning next

- Add fast-check round-trip properties to a Node.js API's query-string and serialization code.
- Config canaries and one-click rollback for feature flags and service config.
- Rolling out a new payload or message format reader-first across Kafka consumers and producers.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/agentic-verification-101
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bd822e1193aa9)
