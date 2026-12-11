---
title: "The PHP iceberg"
source: "Hard Coded"
date: 2026-10-23
topic: security
tags: [vulnerability-management, patching, supply-chain-security, security-news]
link: ""
---

## Summary

The lead story recaps the week of PHP2Shell, two critical unauthenticated remote code execution flaws present in every PHP version since 5.4, found by researchers using AI models. Official fixes shipped a day early, after the CVE IDs leaked, and only for PHP 8.2 and newer. Reports said exploitation attempts began days before public disclosure, so either details leaked or attackers already knew the decade-old bugs and raced the patch. AI labs said such findings will rise sharply, and the author expects a long tail of compromised unpatched sites. The rest of the issue is a roundup of general tech news.

## Key takeaways

- Unsupported runtime versions may get no official patch at all; staying on an old PHP (or Node.js) line means depending on third-party or community backports.
- Exploitation can start before disclosure, so patch windows for internet-facing runtimes need to be hours or days, not weeks.
- Defenders face a timing squeeze: patch fast enough to beat exploits, but not so blindly that a compromised dependency release (the issue cites a LiteLLM supply-chain incident) is pulled in.
- AI-assisted code auditing is surfacing long-hidden bugs in mature open-source code at scale, so expect more critical advisories.
- A side item: a certificate authority's intermediate TLS certificates were generated with tiny private keys, were compromised and then blocked by browsers.

## Worth learning next

- Node.js release lines, end-of-life dates and how fast critical security releases are applied in your services
- Dependency pinning, lockfiles and staged rollouts that balance fast patching against supply-chain risk
- Container image rebuild and redeploy pipelines for urgent runtime patches on Kubernetes
