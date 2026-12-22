---
title: "Before you pay for longer cache retention, fix the order"
source: "newline"
date: 2026-12-18
topic: ai-engineering
tags: [prompt-caching, prefix-caching, prompt-design, llm-cost, token-cost]
link: "https://www.newline.co/@Dipen/how-to-build-ai-apps-route-models-cache-prompts-and-control-inference-costs--07817e9c"
gmail_thread: "1a288db17ffd32fb"
---

## Summary

Before paying for longer prompt-cache retention, check that the prompt is ordered so its prefix can be reused at all. The email walks through a support assistant: stable instructions, then tool schemas, then reference docs before the cache breakpoint, with history, timestamp and the user's question after it. It explains how to verify cache reads, the minimum-length and expiry traps, and the write-versus-read pricing that decides whether paid caching pays off. It previews a newline article on three inference cost levers.

## Key takeaways

- A timestamp or any per-request value near the top of the prompt can drive the cache hit rate to zero; one production agent went from 7% to 84% hits mainly by moving fast-changing content out of the reusable opening and adding breakpoints.
- Order the prompt: instructions, then tool schemas, then reusable reference docs, then the breakpoint, then conversation history, timestamp and question. Append mid-session updates rather than editing the prefix.
- Changing a tool's name, description, schema or even its position in the list breaks the prefix match.
- Test it: send a request, resend with only the question changed and check the reported cache-read tokens; if there are none, diff the serialized prompt your app actually sent, not the template.
- A prefix below the provider's minimum length runs at full price with no error, and the cache clock may start at request start, so a four-minute stream leaves about a minute on a five-minute entry.
- Anthropic pricing as quoted: five-minute write 1.25x input rate, one-hour write 2x, reads 0.1x or less; break-even is the second use for five minutes and the third for one hour.

## Links

- [How to build AI apps: route models, cache prompts and control inference costs](https://www.newline.co/@Dipen/how-to-build-ai-apps-route-models-cache-prompts-and-control-inference-costs--07817e9c) — The full newline article behind the email; per the email it also covers why a 100,000-token request can cost less on a pricier model with a cached prefix, and how to reserve each call's worst-case cost before sending it. (not read: from issue text)

## Packages and tools

- [Anthropic prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) — Claude API feature with cache breakpoints and five-minute or one-hour retention, whose pricing the email quotes. · area: ai-llm

## Worth learning next

- Add cache-read token metrics to an LLM-calling Node.js service and alert when the hit rate drops after a prompt change.
- Model the cost of cache writes versus reads for your own traffic pattern before choosing a retention window.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a288db17ffd32fb)
