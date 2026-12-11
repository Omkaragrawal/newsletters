---
title: "PHP2Shell, packet to process"
source: "SecPro"
date: 2026-10-30
topic: security
tags: [php, incident-response, security-operations, vulnerability-management, patching]
link: "https://secpro.substack.com/p/php2shell-packet-to-process"
---

## Summary

A follow-up to the PHP2Shell emergency (CVE-2026-109618 and CVE-2026-109619, both rated critical) on a narrow question: how do you show that an attacker actually executed code, and not just sent suspicious traffic? It works through a public honeypot report that ties 35 execution-stage requests to 35 shells started by Apache workers. It adds Fastly's finding that broad signatures mislabel unrelated campaigns, and a public dispute over whether early reports showed successful exploitation. The lesson is to build an evidence ladder from request to memory pressure to disclosure to process execution, and to keep "patched" separate from "investigated".

## Key takeaways

- Start below the application: find the serving interface (mod_php is highest risk), the loaded PHP build, extensions and worker lifecycle. A version banner is not enough, because backports, container runtimes and old workers still in memory can all differ from what is on disk.
- The observed chain has four roles: memory pressure, disclosure (a large session cookie leaking memory to beat ASLR), more memory pressure, then execution. In the sample, the shell started about 0.4s after the final request and the worker crashed about 0.7s later.
- Signatures are not verdicts. In Fastly's sample, almost all matches for two circulating PHP2Shell signatures were actually other campaigns. Classify the request family first, then confirm the outcome with runtime evidence.
- Keep response data, not just requests. Treat a crash as a possible post-compromise event: look for shells or interpreters spawned by the web worker and keep command lines, parent IDs and container-to-host links.
- Count carefully: 35 shell starts are 35 observations, not victims or a success rate. Record whether an alert is a probe, an attempt, a lab demo or observed execution, and keep the source's own qualifiers when summarising.
- Fixed versions are PHP 8.2.35, 8.3.36, 8.4.27 and 8.5.12 (8.1 and older need an upgrade). After updating, restart the actual serving workers and rebuild containers, and preserve worker memory on suspect hosts before restarting.

## Worth learning next

- Process-level runtime detection in containers (Falco or eBPF tools on Kubernetes) to alert when a web worker spawns a shell.
- Proving which runtime version is actually serving traffic in Docker/Kubernetes deployments, and forcing worker restarts after patches.
- Structuring incident timelines and evidence logs (activity time vs collection time vs conclusion time) for security incidents in an observability stack.
