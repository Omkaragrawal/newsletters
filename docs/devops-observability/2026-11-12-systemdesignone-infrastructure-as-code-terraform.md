---
title: "Infrastructure as Code - A Deep Dive"
source: "System Design Newsletter (Neo Kim)"
date: 2026-11-12
topic: devops-observability
tags: [terraform, infrastructure-as-code, state-management, aws]
link: "https://newsletter.systemdesign.one/p/how-terraform-works-internally"
---

## Summary

A guest deep dive into how Terraform works internally. It contrasts imperative scripts with declarative IaC, then explains Terraform's architecture (Core, gRPC provider plugins, backends), why state exists and how to protect it, and how Terraform builds a dependency graph from references to order and parallelise changes. The lifecycle, drift detection and CI/CD sections are subscriber-only.

## Key takeaways

- Declarative IaC describes the desired end state; Terraform diffs it against state plus live provider reads to decide create/update/replace/delete. It only checks reality when you run a command, so drift is not auto-corrected.
- Terraform Core plans and coordinates; providers run as separate processes over a gRPC plugin protocol and own platform-specific CRUD; the backend only decides where state lives (remote state does not mean remote execution).
- State maps config addresses (e.g. `aws_instance.web`) to real object IDs; removing a block plans a delete because state still references the object.
- Production state hygiene: remote backend with locking, restricted access, encryption/backups/versioning, keep state and saved plans out of Git, avoid force-unlock unless the original run has ended. Sensitive values are hidden in output but stored in state.
- Commit `.terraform.lock.hcl` (provider versions and checksums); it is not the state file.
- Implicit dependencies come from references (`aws_vpc.main.id`); use `depends_on` only for hidden ones, since overuse kills parallelism. Cycles are errors, and destroy runs in reverse order.

## Worth learning next

- Remote state on S3 with locking and per-environment workspaces for an AWS backend.
- Running `terraform plan` as a PR check in CI with reviewed applies.
