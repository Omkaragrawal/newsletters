---
title: "A 404 is the easy half. Scoring a package that actually exists is where we got it wrong. | DEV Digest"
source: "DEV Digest"
date: 2026-10-01
topic: security
tags: [supply-chain-security, slopsquatting, least-privilege, aws-bedrock, typescript, digest]
link: ""
gmail_thread: "1a0f81589ea34036"
---

## Summary

A weekly DEV Community digest linking community posts with one-paragraph summaries. The most useful items are on detecting LLM-hallucinated package names, why code review is no longer a security boundary when AI writes code, and building a support agent on Amazon Bedrock AgentCore. Others cover type guards that keep child-node narrowing in the TypeScript compiler API, browser-only image-to-PDF conversion, the future of frontend roles and a self-taught developer's essay. The digest only links tracking URLs, so the post links are not listed here.

## Key takeaways

- Flagging hallucinated ("slopsquatted") packages: a non-existent name (404) is the easy case; for names that do exist, compare the package's registration date with when the model first generated the name rather than its absolute age, which cuts false positives on legitimately new libraries.
- With AI making code cheap to produce, reviewing who wrote it no longer guarantees safety; the runtime should enforce least authority, giving untrusted modules explicit, narrow permissions instead of relying on sandboxes and good behaviour.
- Building a customer-support agent on Amazon Bedrock AgentCore showed that wiring tools, APIs, data sources and cloud infrastructure together is harder than the model part.
- Reusable TypeScript type guards often lose the narrowed types of nested children; composing runtime checks with refinement helpers keeps precise types without duplicating definitions.
- Client-side image-to-PDF conversion needs pixel limits, selective decoding and bounded canvas rendering to avoid crashing the browser, trading quality and speed against memory.

## Packages and tools

- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) — AWS service for deploying and operating AI agents with tools and memory · area: ai-llm

## Worth learning next

- Checking new npm dependencies (age, maintainers, install scripts) before an AI-suggested install
- Node.js permission model (`--permission`) for least-authority execution

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0f81589ea34036)
