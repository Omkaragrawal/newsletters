---
title: "#254: TeamCity, Ransomware and the New Value of Development Infrastructure"
source: "_secpro"
date: 2026-10-02
topic: security
tags: [ci-cd-security, deserialization, ransomware, vulnerability-management, supply-chain-security]
link: "https://secpro.substack.com/p/254-teamcity-ransomware-and-the-new"
gmail_thread: "1a0fd59d0a9fa056"
---

## Summary

An analysis of CVE-2026-63077, a critical unauthenticated remote-code-execution flaw in JetBrains TeamCity On-Premises that CISA says ransomware groups are now exploiting. It explains the unsafe XStream deserialisation in the agent polling protocol, the gadget chain to code execution, the exploitation timeline, and why a CI/CD server is such a valuable foothold. It ends with a defender checklist. A sponsor slot opens the email.

## Key takeaways

- Root cause: TeamCity added its allowlisted classes on top of XStream's default permissions instead of starting from `NoTypePermission.NONE`, so attacker-controlled XML on the unauthenticated `/app/agents/v1` endpoints could build arbitrary object graphs (CVSS 9.8, fixed in 2025.11.7 and 2026.1.3).
- The chain uses only legitimate components (XStream, FreeMarker, Apache DBCP, HSQLDB): a crafted `BasicDataSource.getConnection()` runs HSQLDB `SCRIPT` to drop a JSP into the web root, and an HTTP request to it executes code.
- A CI/CD server holds repository, registry, cloud and deployment credentials and can alter build artefacts, so its blast radius is defined by what it is trusted to reach, not by its own data.
- Exploitation came fast: KEV listing on 5 August, about 700 exposed vulnerable servers soon after disclosure, falling to about 160 by late September.
- Detection hints: `ConversionException` in `teamcity-server.log` needs investigation; `ForbiddenClassException` on a patched server suggests a blocked attempt; rogue build agents named `scan...` indicate probing.
- Defence: patch or restrict network access, hunt for stray JSPs and processes, rotate secrets the server could read, map downstream access, run with least privilege, separate server from agents and prefer short-lived, narrowly scoped credentials.

## Packages and tools

- [JetBrains TeamCity](https://www.jetbrains.com/teamcity/) — CI/CD server affected by the deserialisation RCE in its on-premises edition. · area: devops-infra
- [XStream](https://x-stream.github.io/) — Java XML object serialisation library whose permission model was misconfigured. · area: utilities

## Worth learning next

- Least-privilege, short-lived credentials for CI (OIDC to AWS instead of stored keys)
- Why `JSON.parse` is safe but object-revival libraries in Node.js are not

## Source

- Issue on the web: https://secpro.substack.com/p/254-teamcity-ransomware-and-the-new
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0fd59d0a9fa056)
