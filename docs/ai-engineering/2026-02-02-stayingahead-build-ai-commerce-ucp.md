---
title: "[BUILD] ai commerce developer tools"
source: "Staying Ahead (Vaibhav Sisinty)"
date: 2026-02-02
topic: ai-engineering
tags: [agent-protocols, agent-payments, api-design, idempotency]
link: "https://www.stayingahead.com/p/build-ai-commerce-developer-tools"
gmail_thread: "19c1e58510bab002"
---

## Summary

A hands-on walkthrough of Google's Universal Commerce Protocol (UCP), announced on January 11, 2026, which aims to replace the N×N custom integrations between AI assistants and merchants with one standard. The author builds a small UCP-compliant record store from CSV files loaded into SQLite, runs the reference FastAPI server, and walks through capability discovery, creating a checkout session, applying a discount and completing the purchase. It ends with the open question of adoption, since OpenAI (with Stripe) and Microsoft have competing commerce protocols, and adds three dev tools of the week.

## Key takeaways

- Discovery works like `.well-known/openid-configuration`: a merchant publishes a capability file at a well-known URL, and capabilities compose (`discount` extends `checkout`) instead of being a flat list.
- Checkout is three calls on any compliant store: create a cart session, optionally apply discounts, complete the purchase.
- The merchant is the price authority: the agent sends item ID and price, and the server rejects a mismatched price, so a hallucinated cheaper price can't go through.
- Session status moves `incomplete` to `completed` irreversibly and a second complete is rejected, which prevents duplicate charges from retried agent calls.
- Discount `allocations` use JSONPath to tie every discounted amount to a line item, and expired codes come back as an empty `applied` array rather than a silent failure. Store prices as integer cents (3500 for $35.00).
- Production agents must handle failure at every transition: expired discount, declined payment, stock running out between cart and completion.

## Links

- [Universal Commerce Protocol (Google Merchant docs)](https://developers.google.com/merchant/ucp) — Google's documentation for UCP, the open standard for agent-driven product discovery, carts, checkout, discounts and post-purchase flows. (not read: fetch limit)

## Packages and tools

- [Universal Commerce Protocol](https://developers.google.com/merchant/ucp) — Open agentic-commerce standard from Google, co-developed with Shopify; ships a Python SDK and a FastAPI reference server. · area: ai-llm
- [mactop](https://github.com/metaspartan/mactop) — Terminal monitor for Apple Silicon showing CPU/GPU use, power, temperatures and Thunderbolt bandwidth without sudo, with JSON export. · area: cli-terminal
- [npmgraph](https://npmgraph.js.org/) — Interactive dependency graph viewer for any npm package, useful for spotting bloat and circular dependencies. · area: build-tooling
- [BentoML](https://bentoml.com/) — Open-source framework for serving ML and LLM models in production with batching and autoscaling. · area: ai-llm
- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework used by the UCP reference server. · area: web-frameworks

## Worth learning next

- Idempotent, state-machine checkout APIs in Node.js: irreversible transitions, server-side price checks, integer money amounts.
- Capability discovery via well-known URLs (OpenID Connect discovery, UCP) and how agents negotiate features.

## Source

- Issue on the web: https://www.stayingahead.com/p/build-ai-commerce-developer-tools
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c1e58510bab002)
