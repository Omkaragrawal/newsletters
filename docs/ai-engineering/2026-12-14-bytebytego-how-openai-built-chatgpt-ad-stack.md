---
title: "How OpenAI Built ChatGPT's Ad Stack: An Intro to Chat-Based Ad Systems"
source: "ByteByteGo"
date: 2026-12-14
topic: ai-engineering
tags: [ad-systems, case-study, ai-agents, retrieval, latency]
link: "https://blog.bytebytego.com/p/how-openai-built-chatgpts-ad-stack"
gmail_thread: "1a275671a2afb467"
---

## Summary

A walkthrough, with input from two OpenAI engineers, of how a classic search-ads pipeline (normalise, rewrite, retrieve, rank, auction) was rebuilt for chat. In chat, intent builds over many turns, so OpenAI keeps a stateful session and lets a post-trained LLM orchestrator call the traditional ad steps as tools in a loop. All of it runs beside the answer and is dropped if it's late.

## Key takeaways

- The traditional pipeline survives as tools; the LLM decides how to use them. A fixed execution graph of microservices can't go back and write a better query when retrieval is weak; an agent loop can inspect candidates, reject them all and retry (hill climbing with a per-country attempt cap).
- Keep side work off the critical path: ad selection runs in separate services and models, races the answer, and times out silently if the answer finishes first. A longer answer leaves room for more attempts and better ads.
- Use the LLM for judgment, classical models for volume: fit is judged by the orchestrator, but click and conversion predictions use cheap neural models; final ranking blends both.
- Classic ranking is expected value per impression = bid x pCTR: $1.00 at 8% pCTR ($0.08) beats $2.00 at 3% ($0.06).
- Chat needs a stateful session because intent spans turns; deciding how long old context stays relevant was settled by thousands of small experiments. Advertisers never see conversations.
- The orchestrator is trained with stronger reasoning models as judges (LLM-as-a-judge), and the same setup can train smaller orchestration or retrieval models.

## Links

- [Expanding access to AI with ChatGPT ads](https://openai.com/index/expanding-access-to-ai-with-chatgpt-ads/) — OpenAI's announcement of the ads milestone (over $1B annualised run rate within 200 days). (not read: from issue text)
- [Testing ads in ChatGPT](https://openai.com/index/testing-ads-in-chatgpt/) — The February 2026 start of ads in ChatGPT. (not read: from issue text)
- [How we built ChatGPT's novel ad stack for user trust and relevance](https://openai.com/index/building-chatgpt-ad-stack/) — OpenAI's engineering post: a separate ad service with its own models, a post-trained orchestrator with a stateful session calling tools to build queries, retrieve, filter, score and nominate for an auction, and personalisation only from non-sensitive data with opt-in.
- [OpenAI tests Sponsored Agents in ChatGPT](https://thenextweb.com/news/openai-chatgpt-sponsored-agents-ads-manager-hubspot-shopify) — After clicking an ad, users can open a clearly labelled, separate chat with an agent sponsored by the advertiser, then follow a link to its site.

## Worth learning next

- Inverted indexes plus embedding retrieval, and two-pass ranking (light model then heavy re-scorer) under a tight latency budget.
- The "race and drop if late" pattern for optional enrichments in Node.js (Promise.race with AbortController timeouts).

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-openai-built-chatgpts-ad-stack
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a275671a2afb467)
