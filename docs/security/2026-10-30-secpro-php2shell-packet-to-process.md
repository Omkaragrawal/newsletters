---
title: "PHP2Shell, packet to process"
source: "SecPro"
date: 2026-10-30
topic: security
tags: [php, incident-response, security-operations, vulnerability-management, patching]
link: "https://secpro.substack.com/p/php2shell-packet-to-process"
gmail_thread: "1a18dc83cc9c699f"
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

## Links

- [0x4D31: PHP2Shell exploitation observed, packet-to-process RCE evidence](https://github.com/0x4D31/honeypot-data/blob/main/reports/php2shell/2026-10-24-confirmed-rce.md) — Honeypot report from 24 October 2026 that pairs packet captures with process records for 35 shell executions started by Apache workers from two source addresses. It documents a four-stage multipart exploit chain with a memory-disclosure step and a leak-guided address adjustment, consistent with a public proof of concept for CVE-2026-109618.
- [PHP advisory GHSA-w8hw-w9fx-j79w (CVE-2026-109618)](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w) — Critical advisory: PHP's out-of-memory handling jumps out with longjmp and can leave request memory in a broken state that shutdown later processes, allowing unauthenticated code execution. Fixed in 8.2.35, 8.3.36, 8.4.27 and 8.5.12.
- [PHP advisory GHSA-6wmf-4rv5-p3rp (CVE-2026-109619)](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp) — Critical use-after-free where global state left by one request is reused by a later request in the same worker, which can lead to code execution. Same fixed versions as the first advisory.
- [PHP 2026 news archive](https://www.php.net/archive/2026.php) — PHP's announcements, including the 21 October releases that fix both CVEs with no full configuration workaround, and the 23 October advice to disable session upload progress against a narrower follow-up issue (CVE-2026-115560) tied to switching the session serializer at runtime.
- [Google Cloud: Responding to core PHP vulnerabilities](https://cloud.google.com/blog/products/identity-security/responding-to-core-php-vulnerabilities-cve-2026-109618-cve-2026-109619) — Google and Mandiant guidance to upgrade and redeploy, with interim defences such as managed WAF rules, disabling upload progress, smaller post and upload limits, cgroup memory limits, blocking outbound traffic and shell execution, and watching for oversized PHPSESSID cookies.
- [Fastly: PHP2Shell, finding the needles in a haystack](https://www.fastly.com/blog/how-fastly-detected-and-built-a-coordinated-response-to-php2shell) — Fastly reports scanning for PHP2Shell about nine hours before the coordinated release and advises hunting by multipart boundary strings rather than user agents or body sizes, after first ruling out look-alike React2Shell and wp2shell traffic.
- [PHP embargo decision and public replies](https://www.linkedin.com/posts/danlorenc_i-wanted-to-share-what-happened-with-the-activity-7518756994284077056-FeE_) — A LinkedIn post and reply thread the article cites for the public disagreement over the embargo and over whether early reports showed real successful exploitation. (not read: failed)

## Packages and tools

- [PHP](https://www.php.net/) — The interpreter itself; 8.2.35, 8.3.36, 8.4.27 and 8.5.12 fix PHP2Shell, and 8.1 and older get no fix. · area: runtime
- [Apache HTTP Server (mod_php)](https://httpd.apache.org/) — Web server whose embedded mod_php deployment the article rates as highest risk; the honeypot shells were children of Apache workers. · area: http-networking

## Worth learning next

- Process-level runtime detection in containers (Falco or eBPF tools on Kubernetes) to alert when a web worker spawns a shell.
- Proving which runtime version is actually serving traffic in Docker/Kubernetes deployments, and forcing worker restarts after patches.
- Structuring incident timelines and evidence logs (activity time vs collection time vs conclusion time) for security incidents in an observability stack.

## Source

- Issue on the web: https://secpro.substack.com/p/php2shell-packet-to-process
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a18dc83cc9c699f)
