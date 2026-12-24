---
title: "How to Steal an AI Model’s Private Thoughts"
source: "ByteByteGo"
date: 2026-08-25
topic: security
tags: [ai-security, reasoning-traces, encryption, replay-attacks, prompt-injection, secrets-leakage]
link: "https://blog.bytebytego.com/p/how-to-steal-an-ai-models-private"
gmail_thread: "1a03990a4b23e13f"
---

## Summary

Explains an August 2026 paper from MATS Research, the ELLIS Institute Tübingen and the Max Planck Institute showing that the encrypted reasoning blocks Anthropic, OpenAI and Google return to API clients can be replayed into a cheaper model of the same family, which then prints the hidden reasoning in plaintext. Providers encrypt the trace and hand it back so their servers stay stateless; the block is an AEAD envelope that authenticates model name and version but not the account or session, apparently under one global key. That makes blocks valid across sessions, users and often models, and small models with little anti-distillation training act as "fuzzy decoders". The article walks through the extraction method, its verification via billed reasoning-token counts, four attack vectors (distillation, jailbreaking, secrets in published agent logs, prompt injection through planted blocks) and the proposed fixes.

## Key takeaways

- Authenticate the context, not just the content: an AEAD envelope proved the block came from the provider unmodified, but without an account or session ID in the associated data, any valid block was valid everywhere. Bind tokens and blobs to who and where they were issued.
- Stateless designs push state to the client, and client-held state can be replayed: the same lesson as unbound JWTs or signed cookies.
- A model family is only as secure as its weakest member: flagship models had anti-distillation training and output filters, but a cheaper sibling accepting the same blocks transcribed their reasoning.
- Sanitising logs only reaches plaintext: in 6,708 public agent sessions from GitHub and Hugging Face, decoded blocks held 62 API keys, 33 passwords, 24 access tokens and 7 private keys; strip encrypted reasoning blocks before publishing traces, never just scrub the visible text.
- Resuming someone else's agent run is a prompt-injection path: a planted block with an instruction made a later session upload a presentation to an external address.
- Verification trick: billing reports exact reasoning-token counts, so re-tokenising a recovered trace and comparing counts checks its faithfulness (close to 1:1 for Claude across 120 problems).
- Fixes: put the account ID in the authenticated data (cheap, kills cross-user replay); hash-chain blocks per session with a Merkle tree for pruned history; rotate keys for already-published blocks; reject envelopes from a different model version at the gateway.
- Displayed reasoning summaries can diverge from the real trace (one recovered trace started from a remembered answer and worked backwards), and GPT traces were often telegraphic, which weakens trace-based monitoring.

## Links

- [Stealing Reasoning Traces from Proprietary LLM APIs](https://arxiv.org/abs/2608.09867) — The paper behind the article: cross-session, cross-user and cross-model replay of encrypted reasoning blocks, extraction via smaller models, and a scan of public agent logs for leaked secrets. (not read: fetch limit)
- [Let's talk about encrypted reasoning (Matthew Green)](https://blog.cryptographyengineering.com/2026/05/29/fooling-around-with-encrypted-reasoning-blobs/) — Shows the encrypted reasoning blobs from OpenAI and Anthropic replay across sessions and accounts, suggesting one global key, and that size and timing of hidden reasoning can leak secret-dependent bits; urges better key management.
- [How to Steal Reasoning Without Reasoning Traces](https://arxiv.org/abs/2603.07267) — Earlier work on distilling a model's reasoning from approximate traces, cited for raising MATH500 accuracy from 68.4% to 76.0% over answer-only training. (not read: fetch limit)
- [Leaky Thoughts: Large Reasoning Models Are Not Private Thinkers](https://arxiv.org/abs/2506.15674) — Research showing that reasoning traces carry users' private data and can leak it, even when the final answer does not. (not read: fetch limit)

## Packages and tools

- [Teleport](https://goteleport.com) — Zero-trust access platform; the sponsor slot pitches least-privilege, just-in-time access and audit logs for AI agents calling MCP servers. · area: security

## Worth learning next

- AEAD associated data and token binding: how to scope signed or encrypted client-held state (JWT audience and subject claims, session binding).
- Handling LLM API responses in Node.js services: never log or persist raw reasoning or signature fields alongside user data.
- Prompt-injection defences for agents that resume or import shared sessions.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-to-steal-an-ai-models-private
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a03990a4b23e13f)
