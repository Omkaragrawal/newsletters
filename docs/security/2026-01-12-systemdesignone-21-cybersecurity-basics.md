---
title: "21 Cybersecurity Basics You Need for Modern Software Roles"
source: "The System Design Newsletter"
date: 2026-01-12
topic: security
tags: [authorization, owasp, secrets-management, least-privilege, threat-modeling, csrf]
link: "https://newsletter.systemdesign.one/p/cybersecurity-fundamentals"
gmail_thread: "19bb21d1f43c5fc9"
---

## Summary

Guest post by Saed Farah, a security engineer at Google, written as a short security handbook for engineers who ship code that touches users, data or money. It walks through 21 terms in six groups: foundations (attack surface, threat model, CIA triad), identity and access (authentication, authorisation, least privilege), core defences (encryption, hashing, TLS), network security (firewalls, zero trust, VPNs), application risks (SQL injection, XSS, CSRF, SSRF) and cloud-era concerns (IAM, secrets, containers), ending with rate limiting and logging. Each term comes with where teams usually get it wrong.

## Key takeaways

- Most breaches come from authorisation, not authentication: check permissions on every action and every object (the classic IDOR is changing an ID in a URL), never trust client-side checks, and watch for hidden admin endpoints.
- The attack surface is everything the system touches, including webhooks, upload flows, background jobs, queues, third-party callbacks and forgotten features; map it often and delete dead paths.
- Threat-model each feature with STRIDE: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege.
- SSRF turns a harmless "fetch this URL" feature (link previews, image processing, webhooks that fetch data) into cloud takeover via the metadata endpoint; block internal IP ranges, restrict protocols and avoid raw fetches of user-supplied URLs.
- Hash passwords with bcrypt, scrypt or Argon2 (deliberately slow); MD5 and SHA-1 are broken and should be replaced first. Encryption is only as strong as key handling: no keys in Git, source code or on app servers.
- XSS is fixed by escaping output, not just sanitising input; CSRF by tokens, SameSite cookies and re-auth for sensitive actions; SQL injection by parameterised queries, and ORMs do not always protect you.
- Least privilege everywhere: no wildcard IAM actions, no admin-rights Lambdas or services, review roles that were meant to be temporary; many big cloud breaches were one overpowered role or one leaked key.
- Keep secrets in a manager (AWS Secrets Manager, Vault, KMS-backed parameters) with rotation, run containers as non-root on minimal base images, rate-limit login and API endpoints, and alert on unusual patterns such as failed-login spikes or a service calling something new.

## Links

- [Security Engineering Weekly](https://secengweekly.substack.com/) — The guest author's weekly newsletter on security engineering, cybersecurity and Kubernetes drawn from his own work.

## Packages and tools

- [bcrypt](https://www.npmjs.com/package/bcrypt) — Slow adaptive password hashing, recommended for password storage. · area: security
- [Argon2](https://www.npmjs.com/package/argon2) — Memory-hard password hashing algorithm, recommended alongside bcrypt and scrypt. · area: security
- [AWS Secrets Manager](https://aws.amazon.com/secrets-manager/) — Managed secret storage with automatic rotation and access tracking. · area: security
- [HashiCorp Vault](https://www.vaultproject.io/) — Secrets vault for storing, rotating and auditing credentials. · area: security
- [AWS KMS](https://aws.amazon.com/kms/) — Key management service backing encrypted parameters. · area: security
- [AWS CloudTrail](https://aws.amazon.com/cloudtrail/) — Audit log of AWS API actions, named as a monitoring source. · area: observability
- [Nginx](https://nginx.org/) — Reverse proxy where rate limits are often enforced. · area: http-networking

## Worth learning next

- Audit a Node.js API for IDOR: list every route that takes an object ID and confirm an ownership or permission check runs server-side on each.
- Add SSRF protection to any URL-fetching code (block private and link-local ranges after DNS resolution, allow only http and https) and read the OWASP IDOR and NIST RBAC material the post suggests.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/cybersecurity-fundamentals
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb21d1f43c5fc9)
