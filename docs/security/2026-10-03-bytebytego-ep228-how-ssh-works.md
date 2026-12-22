---
title: "EP228: How SSH Works"
source: "ByteByteGo"
date: 2026-10-03
topic: security
tags: [ssh, cryptography, llm-serving, ai-agents, evals]
link: "https://blog.bytebytego.com/p/ep228-how-ssh-works"
gmail_thread: "1a102677249fc367"
---

## Summary

This weekly refresher's main item walks through an SSH connection from TCP handshake to authenticated session. The other items list six techniques for making LLM serving efficient, describe an AI agent as a loop of brain, planning, tools, memory and guardrails, and give a three-step recipe for evals. Sponsor slots and a course promo are skipped.

## Key takeaways

- SSH: after version and algorithm negotiation, both sides run a key exchange; the server proves itself with its host key and a signature checked against `known_hosts`, and both sides derive the same session keys independently without ever sending them.
- Public-key login: the server finds the client's key in `authorized_keys` and verifies a signature made with the private key, which never leaves the client.
- Six LLM serving efficiencies: streaming (perceived latency becomes time to first token), quantisation (for example FP8), continuous batching, prefix caching, paged KV cache in fixed blocks, and speculative decoding with a small draft model verified in one pass.
- An agent is a while-loop: the LLM picks an action, the system runs a tool, the result is evaluated, repeat; planning methods include chain of thought, tree of thoughts and Reflexion. Guardrails (sandboxing, human checks, token limits, output validation) matter more as autonomy grows.
- Eval recipe: pick one task, collect inputs with expected behaviour, choose a grader; use code graders where answers are checkable, LLM-as-judge for scale on subjective tasks, and humans for nuanced edge cases.

## Worth learning next

- SSH certificates and short-lived access instead of long-lived `authorized_keys`
- Prefix caching and prompt layout for cheaper LLM calls

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep228-how-ssh-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a102677249fc367)
