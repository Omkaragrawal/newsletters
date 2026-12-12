---
title: "On NemesIIS"
source: "SecPro"
date: 2026-12-11
topic: security
tags: [vulnerability, code-injection, incident-response, aspnet, iis]
link: "https://secpro.substack.com/p/on-nemesiis"
gmail_thread: "1a26628ef6a96376"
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

## Links

- [Rapid7: NemesIIS technical advisory and observed exploitation](https://www.rapid7.com/blog/post/etr-nemesiis-cve-2026-142748-critical-unauthenticated-remote-code-execution-in-microsoft-net-framework/) — Rapid7's write-up of CVE-2026-142748 (CVSS 9.8), disclosed by Microsoft on 8 December 2026, with attackers already running enumeration, harvesting ASP.NET machine keys and deploying Cobalt Strike. It recommends emergency patching, investigation of internet-facing hosts and lists indicators of compromise.
- [Microsoft MSRC: Customer guidance for the out-of-band IIS security update (CVE-2026-105519)](https://www.microsoft.com/en-us/msrc/blog/2026/12/customer-guidance-for-the-out-of-band-iis-security-update-cve-2026-105519) — Microsoft's guidance that the actively exploited IIS access-restriction bypass needs its own emergency Windows update, separate from the .NET Framework fix, and that stolen machine keys may allow continued access. (not read: failed)
- [ASD's ACSC: Critical vulnerability in Microsoft .NET Framework](https://www.cyber.gov.au/alert/critical-vulnerability-in-microsoft-net-framework) — Australian alert on the flaw, cited for the affected platform (classic ASP.NET on .NET Framework) and exposed products such as Exchange web services, SharePoint, RD Web Access and WSUS. (summary from the article)
- [Bitdefender: NemesIIS technical advisory](https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748) — Incident observations including Mallox ransomware attempts running as SYSTEM, stolen secrets, backdoor admin accounts and an IIS connection string used to run commands on an internal SQL Server. (summary from the article)
- [NCSC: Active exploitation of Microsoft .NET Framework ASP.NET](https://www.ncsc.gov.uk/news/active-exploitation-of-vulnerability-affecting-microsoft-net-framework-aspnet) — UK alert listing affected .NET Framework versions 3.5 to 4.8.1 and advising isolation and replacement with fully updated systems where possible. (summary from the article)
- [CERT-EU advisory 2026-024](https://www.cert.europa.eu/publications/security-advisories/2026-024/) — Separates the December IIS, .NET Framework and HTTP.sys flaws, including IIS2Bleed, an HTTP/2 and HTTP/3 range-handling out-of-bounds read that can leak web.config. (summary from the article)
- [Microsoft: KB5143580 Windows Server 2025 out-of-band update](https://support.microsoft.com/en-us/servicing/os/windows-server/2026/12/kb5143580-windows-server-2025-security-update) — The 10 December emergency Windows Server 2025 update for the separate IIS issue. (summary from the article)
- [Microsoft: Understanding ASP.NET dynamic compilation](https://learn.microsoft.com/en-us/previous-versions/aspnet/ms366723%28v=vs.100%29) — Older docs on how ASP.NET parses pages, generates source, compiles it into assemblies and runs them, the pipeline the flaw abuses. (summary from the article)
- [VulnCheck: CVE-2026-142748 NemesIIS analysis](https://www.vulncheck.com/blog/cve-2026-142748-nemesiis) — Analysis of how chained logic bugs let a single request run code on default IIS setups, plus the second IIS flaw CVE-2026-105519 as a Forms authentication bypass and interim mitigations such as disabling legacy path handling.
- [TrustedSec: NemesIIS detection, patch analysis and response](https://trustedsec.com/blog/nemesiis-detection-and-response) — Patch diffing that finds fixes both in filename sanitisation during code generation and in physical-path suffix validation, plus a reproduced variant targeting an existing VB page. (summary from the article)
- [Unit 42: NemesIIS technical analysis and exploitation](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/) — Describes the single crafted GET request that runs code, exploitation within hours of the patch, machine-key theft and second-stage tools, and recommends patching, key rotation, IIS restarts and hunting for odd w3wp.exe children.
- [Searchlight Cyber: NemesIIS, the path to RCE in Microsoft IIS](https://www.slcyber.io/research/nemesiis-writeup) — The original research write-up chaining legacy ASP.NET path traversal, a stale-pointer bug in IIS cookieless URL rewriting and code injection through unescaped filenames in the VB.NET compiler.
- [Microsoft: Path normalisation mitigation](https://learn.microsoft.com/en-us/dotnet/framework/migration-guide/mitigation-path-normalization) — Docs on the path normalisation change for apps targeting .NET Framework 4.6.2 and later, and how older targets keep the old behaviour. (summary from the article)
- [NOC: The first 18 hours of NemesIIS exploitation](https://noc.org/articles/nemesiis-cve-2026-142748-first-day-exploitations) — Explains how the public demo proves execution by setting a marker response header from a type initializer, and counts 961 attempts from 34 addresses all blocked at its edge. (summary from the article)
- [Huntress: NemesIIS exploitation, incident updates and detection guidance](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet) — Reports attackers running discovery and dropping webshells, cryptominers and credential-theft tools, and urges patching with restarts, hunting for the published indicators and rotating machine keys after suspected compromise.
- [Check Point: Observed mass exploitation attempts of NemesIIS](https://blog.checkpoint.com/security/check-point-research-observed-mass-exploitation-attempts-of-nemesiis-cve-2026-142748/) — Reports more than 625,000 attempts in its first 30 hours of monitoring, which the article stresses are attempts, not compromises. (summary from the article)
- [Microsoft: Code injection attacks using publicly disclosed ASP.NET machine keys](https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/) — Microsoft's February 2025 research on attackers using known machine keys to forge ViewState that passes validation and runs code in the worker process. (summary from the article)
- [Microsoft: DeviceProcessEvents table](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) — Schema reference for the Defender XDR advanced hunting table the article's w3wp.exe child-process query uses. (summary from the article)
- [CrowdStrike: Response to mass opportunistic NemesIIS exploitation](https://www.crowdstrike.com/en-us/blog/crowdstrike-responds-to-exploitation-nemesiis/) — Reports webshells, assembly loads, commands run through the IIS worker and machine-key harvesting. (summary from the article)
- [Microsoft Tech Community: NemesIIS upgrade guidance and Azure WAF mitigations](https://techcommunity.microsoft.com/blog/azurenetworksecurityblog/addressing-nemesiis-cve-2026-142748-upgrade-guidance-and-azure-waf-mitigations/4580359) — Upgrade steps plus Azure WAF rules against known request patterns, which Microsoft describes as supplementary protection only. (summary from the article)

## Packages and tools

- [ASP.NET on .NET Framework](https://dotnet.microsoft.com/en-us/download/dotnet-framework) — Classic ASP.NET runtime whose dynamic compilation is vulnerable to NemesIIS; ASP.NET Core and modern .NET are not affected. · area: web-frameworks
- [IIS](https://www.iis.net/) — Microsoft's web server; path handling and cookieless rewriting are part of the chain, and CVE-2026-105519 needs its own out-of-band update. · area: http-networking
- [Azure WAF](https://learn.microsoft.com/en-us/azure/web-application-firewall/) — Microsoft's web application firewall, with published supplementary rules for known NemesIIS requests. · area: security
- [Microsoft Defender XDR advanced hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) — KQL hunting over endpoint process telemetry, used for the w3wp.exe child-process query. · area: security
- [Cobalt Strike](https://www.cobaltstrike.com/) — Commercial adversary-simulation framework that attackers deployed after exploitation. · area: security

## Worth learning next
- Parser differentials and request-normalisation bugs (path confusion attacks)
- Secret rotation runbooks after host compromise
- Writing EDR hunting queries for web-worker child processes

## Source

- Issue on the web: https://secpro.substack.com/p/on-nemesiis
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26628ef6a96376)
