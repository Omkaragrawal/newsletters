---
title: "How Modern Apps Manage Passwords, API Keys, and Secrets"
source: "System Design One"
date: 2026-12-17
topic: security
tags: [secrets-management, kubernetes, authentication, access-control, aws]
link: "https://newsletter.systemdesign.one/p/hashicorp-vault-explained"
gmail_thread: "1a283f543cf9d1e9"
---

## Summary

Part 7 of a DevOps series (guest author) on secrets management and how HashiCorp Vault stores, hands out and expires application credentials. It walks through why `.env` files, CI environment variables and Kubernetes Secrets fall short, then explains Vault's architecture: HTTP API and core, auth methods, secrets engines mounted on paths, the encrypted barrier and unsealing, and static (KV) versus dynamic (database) secrets. The free preview stops before the sections on access policies, leases and revocation, and Vault Agent and Kubernetes delivery. Paid post: only the free preview is covered.

## Key takeaways

- Deleting a leaked secret from a repo doesn't revoke it: it stays in Git history and may still be live in production, so a leak always means rotate, not just remove.
- Kubernetes Secrets are only base64-encoded and sit unencrypted in etcd unless encryption at rest is turned on; they need RBAC, and they don't change the real password in the database, so rotation still has to be wired up separately.
- Shared database accounts across services widen the blast radius of one leak, make rotation a coordinated outage risk and hide which service issued a query; per-service credentials fix all three.
- Vault flow: a workload authenticates (Kubernetes service account token, AWS identity or AppRole), gets a token tied to policies, and each request is routed by path to a secrets engine (for example `secret/` for KV, `database/creds/<role>` for generated DB users).
- Dynamic database secrets: Vault creates a fresh username and password per request with an expiry (lease), so no app holds the same password for months and access can be revoked per application.
- KV v1 keeps only the latest value; KV v2 keeps versions so an accidental overwrite can be rolled back. Updating a third-party API key in Vault does not rotate it at the provider.
- Vault starts sealed after a restart; unseal manually with Shamir key shares or automatically through a KMS (such as AWS KMS) or HSM. Unsealing doesn't grant apps access; they still authenticate.

## Links

- [How Modern Apps Manage Passwords, API Keys, and Secrets](https://newsletter.systemdesign.one/p/hashicorp-vault-explained) — The post itself; the email preview has no outbound content links beyond the guest author's profiles.

## Packages and tools

- [HashiCorp Vault](https://www.vaultproject.io/) — Secrets manager with auth methods, policies, KV and dynamic secrets engines, leases and audit logs. · area: security
- [AWS KMS](https://aws.amazon.com/kms/) — Managed key service; one option for Vault auto-unseal. · area: security

## Worth learning next

- Dynamic Postgres credentials from Vault for a Node.js service, including how the app reconnects when a lease is renewed or expires.
- Kubernetes secret delivery: encryption at rest for etcd, External Secrets Operator or the Vault Agent injector, and RBAC scoping.
- Secret scanning in CI (pre-commit and push protection) so credentials never reach Git history.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/hashicorp-vault-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a283f543cf9d1e9)
