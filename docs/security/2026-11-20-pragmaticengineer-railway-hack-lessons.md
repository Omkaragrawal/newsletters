---
title: "The Pulse: What can we learn from the Railway hack?"
source: "The Pragmatic Engineer"
date: 2026-11-20
topic: security
tags: [incident-response, supply-chain, secrets-management, ci-cd, ai-security]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-132"
---

## Summary

Breaks down Railway's public postmortem of a breach in which attackers, likely helped by safeguard-free ("abliterated") AI models, went from a build-system file-read bug to decrypting customers' AI provider keys in about a day. It walks through the four attack phases, what was different about an AI-assisted attacker, the trade-offs Railway made during response, and the structural fixes. It also contrasts this with a competitor that was breached the same way days later and handled it worse.

## Key takeaways

- Attack chain: a build-sandbox escape, then stolen build credentials, a Temporal cluster holding build history, the monorepo, a misconfigured OIDC binding giving a short-lived cloud credential, a long-lived credential, SSH, the production DB, and finally KMS decryption of customer env vars.
- AI-assisted attackers turn stolen source into a working plan within hours and keep probing after eviction, so response has to be measured in minutes.
- Storing hashes of customer secrets let Railway send them to AI providers for immediate revocation without exposing the keys.
- Run builds in per-build throwaway VMs, not in shared machines with sandboxes; shared build hosts concentrate valuable credentials.
- Design as if attackers already have your source code; add fine-grained access with strong auth for internal secrets, and decommission unused legacy systems.
- Alert on unusual patterns such as old or invalid credentials being tried on internal services; Railway detected probing within 8 minutes but was still a few minutes behind.

## Worth learning next

- OIDC trust policies for CI/CD (GitHub Actions to AWS IAM) and how to scope them tightly.
- Envelope encryption and KMS key-policy design for customer secrets in a Node.js SaaS.
