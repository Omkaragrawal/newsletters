---
title: "The Pulse: Time to rethink software security because of AI?"
source: "The Pragmatic Engineer"
date: 2026-10-30
topic: security
tags: [security, tls, secrets-management, patching, vulnerability-management, incident-response]
link: "https://newsletter.pragmaticengineer.com/p/the-pulse-time-to-rethink-software"
gmail_thread: "1a18dbfb1602cdd7"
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

## Links

### A week of security incidents

- [PHP2Shell FAQ (Tenable)](https://www.tenable.com/blog/php2shell-cve-2026-109618-cve-2026-109619-frequently-asked-questions-about-critical-php-remote) — Tenable's FAQ on the two critical PHP remote code execution CVEs nicknamed PHP2Shell, released alongside urgent PHP patches (summary from the article)
- [Railway security disclosure, 21 October](https://blog.railway.com/p/security-disclosure-wednesday-october-21st) — Railway's disclosure that customers' encrypted environment variables may have been accessed and decrypted, with advice to rotate every variable and review logs for unusual activity (summary from the article)
- [GitLab 19.5.1 patch release](https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-5-1-released/) — GitLab patch release that fixes a critical remote code execution vulnerability (summary from the article)
- [Node.js v22.23.4 release](https://nodejs.org/en/blog/release/v22.23.4) — Node.js security release fixing 10 critical CVEs, one of them a remote code execution flaw (summary from the article)
- [PingCAP security update, October 2026](https://www.pingcap.com/trust-hub/security/security-update-october-2026/) — PingCAP's account of attackers having near-total access to the TiDB Cloud control plane for about a month, while claiming no customer data stored inside TiDB was accessed (summary from the article)
- [Attacker's PingCAP leak page](https://fulcrumsec.vg/pingcap/) — The attackers' page where they released about 10TB of customer-sensitive data from the PingCAP breach, cited as evidence against PingCAP's claims (summary from the article)

### The eMudhra certificate keys

- [TLS handshake](https://en.wikipedia.org/wiki/Transport_Layer_Security#TLS_handshake) — Wikipedia background on how a TLS handshake uses certificate authority chains to verify HTTPS servers (summary from the article)
- [xkcd 221: Random Number](http://xkcd.com/221/) — The 2007 xkcd comic about a "random" function that always returns 4, cited as an accidental parody of how eMudhra's keys were generated (summary from the article)
- [Mozilla Bugzilla bug 2083449](https://bugzilla.mozilla.org/show_bug.cgi?id=2083449) — The bug where eMudhra explained how its intermediate CA ended up with 384-bit ECC private keys that were tiny, guessable numbers (summary from the article)
- [Protecting Chrome and Android users from compromised eMudhra intermediate CA certificates](https://blog.google/security/protecting-chrome-and-android-users-from-compromised-emudhra-intermediate-ca-certificates/) — Google's post on distrusting the compromised intermediates and evaluating whether to keep trusting eMudhra's remaining CA certificates (summary from the article)

### PHP exploited within hours

- [Coordinated disclosure of critical vulnerabilities (OpenAI)](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/) — OpenAI's account of the industry coalition that coordinated disclosure of the critical PHP vulnerabilities (summary from the article)
- [NSA guidance on PHP](https://x.com/NSACyber/status/2112903220209098897) — The NSA's post urging site owners to patch PHP immediately or take applications offline (summary from the article)
- [Matthew Prince on PHP exploitation](https://x.com/eastdakota/status/2113079352682570051) — Cloudflare's CEO showing attackers were exploiting the PHP bug before the official announcement (summary from the article)
- [Amazon threat intelligence identifies PHP2Shell exploitation before public disclosure](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-identifies-php2shell-exploitation-prior-to-public-disclosure-in-madpot/) — AWS reports that its MadPot honeypots saw PHP2Shell exploit attempts four days before the vulnerability was public (summary from the article)

### The Railway breach

- [Railway incident status page](https://status.railway.com/incident/QH8L8B3E) — Railway's status incident showing it took close to 20 hours to resolve the problem and resume deployments (summary from the article)

### AI changes the attacker's odds

- [Anthropic CEO warns of a cyber "moment of danger" (CNBC)](https://www.cnbc.com/2026/05/05/anthropic-ceo-cyber-moment-of-danger-mythos-vulnerabilities.html) — CNBC's May 2026 report on Dario Amodei warning of a narrow window to fix vulnerabilities as models get better at finding them (summary from the article)
- [OpenCode breach announcement](https://x.com/opencode/status/2111519637049319818) — OpenCode's post that it was breached on 17 October and customers' AI API keys were stolen (summary from the article)
- [Dax Raad on constant attacks](https://x.com/thdxr/status/2113058507628982456) — OpenCode's cofounder saying the company has been under constant attack (summary from the article)
- [Deedy Das on exploiting known CVEs](https://x.com/deedydas/status/2113198509122076693) — A venture capitalist arguing that non-technical people can now exploit known CVEs with AI help (summary from the article)
- [CVE tracker by 0xosprey](https://cve.0xosprey.com/) — A tracker showing the count of publicly disclosed CVEs climbing steeply (summary from the article)

### More vulnerabilities

- [Brotli vulnerability](https://patchtheplanet.org/brotli) — Details of a flaw in the Brotli compression library that can let an attacker take over a service (summary from the article)
- [PHP warns of another unpatched RCE (The Hacker News)](https://thehackernews.com/2026/10/urgent-php-warns-of-another-unpatched.html) — Report that PHP flagged a further important remote code execution CVE that needs fast updates (summary from the article)
- [Linux kernel vulnerabilities posted to LKML (Phoronix)](https://www.phoronix.com/news/LKML-New-Trend-Vulnerabilities) — Phoronix on unpatched Linux kernel vulnerabilities accidentally posted to the public kernel mailing list (summary from the article)
- [Critical flaw in Python's Pillow (The Hacker News)](https://thehackernews.com/2026/10/critical-flaw-in-pythons-popular-pillow.html) — Report on a Pillow image library flaw that lets an attacker run OS commands (summary from the article)

## Packages and tools

- [PHP](https://www.php.net/) — Language runtime hit by the critical PHP2Shell remote code execution bugs, exploited within hours of the patches · area: runtime
- [GitLab](https://about.gitlab.com/) — DevOps platform; patch release 19.5.1 fixes a critical RCE · area: devops-infra
- [Node.js](https://nodejs.org/) — v22.23.4 security release fixes 10 critical CVEs including one RCE · area: runtime
- [Go](https://go.dev/) — New Go release adds a mitigation for the compromised eMudhra intermediate certificate · area: runtime
- [TiDB](https://github.com/pingcap/tidb) — PingCAP's distributed SQL database; its cloud control plane was breached for a month · area: databases-orms
- [Railway](https://railway.com/) — Deployment platform whose customers' encrypted environment variables were accessed and decrypted · area: devops-infra
- [OpenCode](https://github.com/sst/opencode) — Open-source terminal coding agent whose company was breached and lost customers' AI API keys · area: ai-llm
- [Brotli](https://github.com/google/brotli) — Google's compression library with a newly disclosed takeover flaw · area: utilities
- [Pillow](https://github.com/python-pillow/Pillow) — Python imaging library with a critical OS command execution flaw · area: utilities
- [Bun](https://www.npmjs.com/package/bun) — JavaScript runtime named among projects shipping security fixes that week · area: runtime
- [Envoy](https://github.com/envoyproxy/envoy) — Cloud-native proxy named among projects with security fixes · area: http-networking

## Worth learning next

- Automating dependency and base-image updates for Node.js services (Renovate or Dependabot, plus image rebuilds and scanning in CI) so security patches roll out in hours.
- Secrets management on AWS and Kubernetes (Secrets Manager, External Secrets Operator) with rotation that does not need a full redeploy.
- How TLS certificate chains and revocation work, and how Node.js trusts its bundled CA store versus the system store.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/the-pulse-time-to-rethink-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18dbfb1602cdd7)
