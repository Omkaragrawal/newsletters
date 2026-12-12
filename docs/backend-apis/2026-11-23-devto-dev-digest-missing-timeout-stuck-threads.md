---
title: "DEV Community: A Missing Timeout, a Synchronised Block, and 205 Stuck Threads | DEV Digest"
source: "DEV Community"
date: 2026-11-23
topic: backend-apis
tags: [timeouts, thread-pools, certificate-pinning, access-control, android, digest]
link: ""
gmail_thread: "1a208b4776cf5825"
---

## Summary
This DEV Community digest is led by a production incident: one remote call with no timeout, inside a synchronized method, blocked a whole thread pool while the service still looked healthy. It also covers how certificate pinning breaks mobile apps on renewal, an access-control trap with Linux ACL masks and Azure Key Vault, and two parts of an Android workout app's build series. Two personal essays round it out.

## Key takeaways
- Every outbound call needs a timeout, and slow I/O should never run while holding a lock, or one hung request can queue all others behind it.
- Health checks that only test liveness can show "healthy" while every real request times out.
- Pin public key hashes, keep offline backup pins and set expiry so a routine certificate renewal does not brick a mobile app.
- A permission can report success yet grant nothing, for example when an ACL mask caps rights or a policy points at the wrong object ID.
- Release builds can fail in ways debug builds do not, such as dependencies stripped by the shrinker.

## Links

- [A Missing Timeout, a Synchronised Block, and 205 Stuck Threads](https://dev.to/satyaki_saha_367d015583da/a-missing-timeout-a-synchronised-block-and-205-stuck-threads-1m93) — A busy service returned gateway timeouts while Kubernetes saw it as healthy and logs were clean. The cause was an auth call with no timeout inside a synchronized method, so one hung request made every other request wait on the lock. (summary from the issue)
- [Building DotShredzilla (Part 7): Logging From the Lock Screen, 36 Free Badges, and the Backup That Signed Everyone Out](https://dev.to/freerave/building-dotshredzilla-part-7-logging-from-the-lock-screen-36-free-badges-and-the-backup-that-2h55) — Adds lock-screen notification controls with inline replies for logging sets, reworks badges, and describes how backup settings accidentally signed users out. (summary from the issue)
- [Programming at 53: Code Has No Age](https://dev.to/antonioprosperi2svg/programming-at-53-code-has-no-age-3k5f) — A return to programming after decades in manufacturing, from Commodore machines to modern web tools. (summary from the issue)
- [Building DotShredzilla (Part 5): Shipping to Google Play, the Parts Nobody Sees](https://dev.to/freerave/building-dotshredzilla-part-5-shipping-to-google-play-the-parts-nobody-sees-15k1) — The unseen work of publishing an Android app: a release-only crash from stripped transitive dependencies, rest timers kept alive with partial wake locks, and an update flow using Play In-App Updates plus remote version checks. (summary from the issue)
- [Day 90: A Mask in the Way and a Policy Pointing at Nothing](https://dev.to/ndcodes/day-90-a-mask-in-the-way-and-a-policy-pointing-at-nothing-390o) — Setting Linux ACLs with Ansible and Azure Key Vault access shows how permissions can look applied but grant nothing, because of an ACL mask or a wrong object identifier. (summary from the issue)
- [Every request failed the morning the certificate renewed](https://dev.to/minpin_proxy/every-request-failed-the-morning-the-certificate-renewed-certificate-pinning-on-mobile-and-how-to-5gk2) — Explains why strict certificate pinning breaks mobile apps when TLS certificates renew, and safer approaches: pin public key hashes, add backup pins, set expiry and avoid risky configurations on iOS and Android. (summary from the issue)

## Packages and tools

- [Ansible](https://github.com/ansible/ansible) — Automation tool used to apply the Linux ACLs · area: devops-infra
- [Azure Key Vault](https://azure.microsoft.com/products/key-vault) — Secrets service whose access policy pointed at the wrong identity · area: security

## Worth learning next
- Audit your HTTP and RPC clients for default (often infinite) timeouts and set explicit ones.
- Take a thread dump during an incident to spot threads blocked on the same lock.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a208b4776cf5825)
