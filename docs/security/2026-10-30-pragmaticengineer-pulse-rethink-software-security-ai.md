---
title: "The Pulse: Time to rethink software security because of AI?"
source: "The Pragmatic Engineer"
date: 2026-10-30
topic: security
tags: [security, tls, secrets-management, patching, vulnerability-management, incident-response]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-time-to-rethink-software"
---

## Summary

A free bonus issue of The Pulse on a week of security incidents and what they mean when AI speeds up finding and exploiting vulnerabilities. It covers an intermediate CA (eMudhra) whose 384-bit ECC private keys turned out to be tiny numbers, critical PHP remote-code-execution bugs exploited within hours of the patch, and the Railway breach of customer environment variables. It also lists GitLab and Node.js RCE fixes and a month-long attacker presence in PingCAP's TiDB Cloud control plane. The argument is that AI makes attacking far easier and defending harder, so automated patching and continuous security monitoring become essential.

## Key takeaways

- eMudhra's flawed key-generation script made weak second key pairs that were signed by mistake because the key labels looked alike. Nobody tested key quality, and the error went unnoticed for 18 months. Critical crypto ceremonies need automated checks and audits.
- A public patch shows attackers exactly where the bug is. With AI agents, exploitation of unpatched servers starts within hours, and here exploit attempts showed up days before disclosure.
- Railway paused all deployments while telling customers to rotate secrets. Rotating then meant breaking running apps. Incident runbooks need a way to rotate credentials safely during an incident.
- The TiDB breach lasted from September 9 to October 7 before it was found. Without enough access logging and alerting, attackers can stay for weeks.
- Node.js shipped fixes for 10 CVEs including an RCE, and revoked the compromised certificate. Go added a mitigation too. Keeping runtimes on patched versions is a direct exposure question.
- Proposed responses: automate patching (accepting its own risks), assume attackers have zero-days, make automated security monitoring non-negotiable, use AI for defence, and budget for security getting more expensive.
- Later CVEs listed include Brotli (used by Node.js, Bun and Envoy), another PHP RCE, Linux kernel bugs posted publicly by accident, and Python Pillow.

## Worth learning next

- Automating dependency and base-image updates for Node.js services (Renovate or Dependabot, plus image rebuilds and scanning in CI) so security patches roll out in hours.
- Secrets management on AWS and Kubernetes (Secrets Manager, External Secrets Operator) with rotation that does not need a full redeploy.
- How TLS certificate chains and revocation work, and how Node.js trusts its bundled CA store versus the system store.
