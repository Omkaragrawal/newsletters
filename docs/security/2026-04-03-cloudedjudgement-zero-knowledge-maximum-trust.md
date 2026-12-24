---
title: "Clouded Judgement 4.3.26 - Zero Knowledge, Maximum Trust"
source: "Clouded Judgement"
date: 2026-04-03
topic: security
tags: [supply-chain-security, zero-knowledge-proofs, ai-agents, saas-valuations]
link: "https://cloudedjudgement.substack.com/p/clouded-judgement-4326-zero-knowledge"
gmail_thread: "19d537830990e5b9"
---

## Summary

Jamin Ball starts from a 48-hour run of supply-chain incidents (Claude Code's source leaking through a misconfigured npm package, Mercor breached through a compromised LiteLLM dependency, and the axios npm package hijacked by North Korean actors to ship a remote-access trojan) and asks what trust layer will exist once autonomous agents move money and sign contracts. His candidate is zero-knowledge machine learning (ZKML): cryptographic proofs that a specific model with committed weights ran on specific inputs and produced a specific output, without revealing the weights or the data. ZK proofs stayed inside crypto because proving was 100x to 1,000,000x slower than the computation itself, but folding schemes, GPU and dedicated ZK hardware are pushing overhead toward 10,000x and shrinking proofs to under 100 KB. The usual weekly SaaS valuation tables follow.

## Key takeaways

- One misconfigured file, one compromised maintainer or one poisoned dependency can unravel trust across millions of machines; agents widen that attack surface.
- ZK proofs worked in crypto because settlement can wait, proofs can be batched (rollups) and the computations are simple; real-time neural-network inference breaks all three.
- What ZKML could give: proof that an API ran the model and weights it claims (model integrity), that inputs were not tampered with, a verifiable receipt for each agent action, private inference, and agent-to-agent trust.
- Each platform shift needed a trust layer (TLS for the web, sandboxing and review for mobile, IAM and zero trust for cloud); the author bets agents will need one too, and NIST's AI Agent Standards Initiative and Microsoft's Zero Trust for AI point the same way.
- SaaS snapshot: overall median 3.2x EV/NTM revenue, top 5 median 16.4x, high-growth median 10.0x; median net retention 109%, CAC payback 33 months, FCF margin 21%.

## Links

The mail's only content link is a tracking redirect; the page below is the likely target, already cited elsewhere in this repo, and was not opened.

- [North Korea threat actor targets axios npm package (Google Threat Intelligence)](https://cloud.google.com/blog/topics/threat-intelligence/north-korea-threat-actor-targets-axios-npm-package/) — Google's analysis of the state-linked hijack of axios to deliver a cross-platform RAT. (not read: fetch limit)

## Packages and tools

- [axios](https://www.npmjs.com/package/axios) — Widely used HTTP client (about 100M weekly downloads) whose package was hijacked to inject a remote-access trojan · area: http-networking
- [LiteLLM](https://github.com/BerriAI/litellm) — LLM proxy and SDK; a compromised dependency was the entry point for the Mercor breach · area: ai-llm

## Worth learning next

- npm supply-chain defences for Node.js services: lockfiles with integrity hashes, `npm ci`, provenance and trusted publishing, install-script restrictions.
- Basics of zk-SNARKs and folding schemes (Nova) to judge ZKML claims.

## Source

- Issue on the web: https://cloudedjudgement.substack.com/p/clouded-judgement-4326-zero-knowledge
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d537830990e5b9)
