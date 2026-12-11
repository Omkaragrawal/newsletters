---
title: "On NemesIIS"
source: "SecPro"
date: 2026-12-11
topic: security
tags: [vulnerability, code-injection, incident-response, aspnet, iis]
link: "https://secpro.substack.com/p/on-nemesiis"
---

## Summary
A deep dive into NemesIIS, a critical (CVSS 9.8) unauthenticated code-injection flaw in classic ASP.NET on .NET Framework (ASP.NET Core is not affected), and the IIS bugs disclosed around it. ASP.NET's dynamic compilation writes a requested filename into generated Visual Basic source without proper escaping. Path-normalisation and cookieless-rewrite mismatches let attacker-controlled text reach that compiler step. The piece also covers how to reason honestly when evidence is changing fast: separate attempts from successful execution, treat exposure and compromise as different questions, and remember that patching does not undo stolen secrets.

## Key takeaways
- The root cause is the same trust-boundary failure as string-built SQL, here in a code generator. Unicode quote characters and line separators defeat ASCII-only filtering.
- Validation and later processing can act on different representations of the same request (path vs. query after rewriting), so URL inspection at the edge is weak protection.
- Compatibility targets (httpRuntime vs. compilation targetFramework) change effective behaviour. An inventory entry like "4.8" doesn't tell you the real exposure.
- An HTTP 500 can still mean the injected code ran. Response codes alone don't prove patched or not exploited.
- Attackers stole ASP.NET machine keys, which keep working after the patch (malicious ViewState). Rotate keys and secrets after containment.
- Vendor exploitation figures measure different things (attempts vs. compromised hosts) and can't be summed.
- Response: patch both the Framework and the separate IIS updates, restart and verify, preserve evidence before cleanup, and rebuild hosts whose integrity can't be established.

## Worth learning next
- Parser differentials and request-normalisation bugs (path confusion attacks)
- Secret rotation runbooks after host compromise
- Writing EDR hunting queries for web-worker child processes
