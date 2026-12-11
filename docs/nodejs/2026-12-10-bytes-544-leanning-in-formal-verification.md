---
title: "Bytes #544: Leanning In"
source: "Bytes"
date: 2026-12-10
topic: nodejs
tags: [bytes, formal-verification, lean, ci, javascript-ecosystem]
link: "https://bytes.dev/archives/544"
---

## Summary
The lead story is a light-hearted explainer of why formal verification with the Lean proof assistant is moving into web-dev circles. Lean works like a type checker for proofs: the statement to prove is a type, and the proof term must match it. Several well-known JS developers are now experimenting in this space. The "Cool Bits" round-up links to making a CI pipeline 3x faster, Shopify migrating its storefront renderer from Ruby to Rust, Hono 5's "agent-first" release, the Cloudflare CLI reaching GA, and a multi-model coding-agent harness claiming similar results at a third of the cost.

## Key takeaways
- Formal proofs (Lean) build on facts verified step by step, and the kernel checks a proof the way a compiler checks types. Expect more JS tooling experiments with provable correctness.
- Formal verification pairs naturally with AI-written code, since the checker gives independent evidence of correctness.
- Large rewrites to faster languages (Ruby to Rust for a storefront renderer) are increasingly done with heavy agent assistance.
- Multi-model harnesses that route subtasks to cheaper models are a practical cost lever for coding agents.
- The Cloudflare CLI going GA gives agents scripted access to the whole platform, so scope credentials carefully.

## Worth learning next
- A Lean 4 intro tutorial, to understand propositions-as-types
- CI speed-ups: test sharding, caching and remote build execution
