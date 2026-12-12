---
title: "The Pulse: What can we learn from the Railway hack?"
source: "The Pragmatic Engineer"
date: 2026-11-20
topic: security
tags: [incident-response, supply-chain, secrets-management, ci-cd, ai-security]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-132"
gmail_thread: "1a1f52e6c6f4a7d6"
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

## Links

- [Incident report: October security incident](https://blog.railway.com/p/incident-report-october-security-incident) — Railway's postmortem: on 20-21 October an attacker used an unknown build-infrastructure bug to escape isolation and steal a build credential, read other builds' data and a monorepo copy, then abused a misconfigured OIDC binding to reach cloud credentials and decrypt variables for at most about 100,000 workspaces (1.85%), mainly AI provider keys. Fixes include one ephemeral VM per build with a narrowly scoped credential, rebuilt CI access controls, short-lived least-privilege credentials and central audit logging of secret decryption.
- [Project Glasswing](https://www.anthropic.com/glasswing) — Anthropic's April 2026 programme with partners such as AWS, Apple, Google, Microsoft and NVIDIA that gives defenders access to its unreleased Claude Mythos Preview model to find and fix vulnerabilities, backed by $100M in usage credits; the article notes it could have lifted some model restrictions for Railway's responders.
- [How to migrate off Railway](https://northflank.com/blog/how-to-migrate-off-of-railway) — A competitor's migration guide published on the day of Railway's outage, cited as an example of trying to profit from the incident (summary from the article)
- [Northflank status: security incident](https://status.northflank.com/cmvv0rn5a092f14rutwccodpp) — Northflank's status page entry on its own breach nine days later, which the article says it handled worse (summary from the article)
- [Railway CEO's offer of help](https://x.com/JustJake/status/2116357181142663607) — Railway's CEO offering support and information to Northflank after its breach (summary from the article)

## Packages and tools

- [Railway](https://railway.com/) — Deployment platform that suffered the breach and published the postmortem · area: devops-infra
- [Northflank](https://northflank.com/) — Competing deployment platform breached the same way days later · area: devops-infra
- [Temporal](https://github.com/temporalio/temporal) — Durable workflow engine; the attackers reached a Temporal cluster holding build histories · area: messaging-queues
- [OpenID Connect](https://openid.net/developers/how-connect-works/) — Identity protocol; a misconfigured OIDC binding in the deploy pipeline handed the attackers cloud credentials · area: security

## Worth learning next

- OIDC trust policies for CI/CD (GitHub Actions to AWS IAM) and how to scope them tightly.
- Envelope encryption and KMS key-policy design for customer secrets in a Node.js SaaS.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-what-can-we-learn-from-132
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f52e6c6f4a7d6)
