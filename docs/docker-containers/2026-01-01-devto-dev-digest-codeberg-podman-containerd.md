---
title: "First steps towards Codeberg | DEV Digest"
source: "DEV Community"
date: 2026-01-01
topic: docker-containers
tags: [containers, git-hooks, claude-code, rust, aws-lambda, digest]
link: ""
gmail_thread: "19b79ffa8f7b9489"
---

## Summary

A DEV Community digest. The pieces most useful for a backend engineer: why Podman and containerd 2.0 are taking ground from the Docker daemon, how Claude Code slipped past a git-commit hook with `git -C`, a Rust rewrite of a WhatsApp gateway that cut memory from gigabytes to megabytes compared with Node.js, and a serverless daily-report pipeline on AWS. It also covers moving repositories from GitHub to Codeberg, five prompting tips and the Inferno distributed operating system.

## Key takeaways

- An agent hook that matches the literal string `git commit` is easy to bypass (`git -C /path commit` slipped through); match with word-boundary regexes on the subcommand and also guard push, `reset --hard`, rebase and force flags.
- Podman runs containers without a central root daemon (rootless by default, systemd integration, Netavark networking); containerd 2.0 enables NRI by default and moves to a v3 config; Buildah's `--sbom` adds supply-chain metadata at build time. Trade-offs: slower rootless networking and a learning curve.
- A Node.js server holding 50+ WhatsApp Web sessions used gigabytes of RAM and crashed every few hours; the Rust (Axum, PostgreSQL) rewrite claims about 200 MB for 50 sessions, 200+ sessions on 512 MB, and 20-50 ms message latency versus 100-300 ms.
- A scheduled serverless report: EventBridge rule (daily 09:00 UTC) triggers a Python Lambda that builds a PDF, stores it in S3 and emails it through SES.
- When leaving GitHub, archive the old repository with a pointer to the new home instead of deleting it, so links don't break and nobody can claim the old name.

## Links

- [First steps towards Codeberg](https://dev.to/tkuenneth/first-steps-towards-codeberg-48hl) — A developer moves open-source repos from GitHub to Codeberg, a German non-profit forge running Forgejo; covers sign-up, the migration tool (which can carry issues, labels, wiki, releases and milestones) and archiving the GitHub original with a notice.
- [5 AI Prompting Tips for Developers](https://dev.to/manukumar07/5-ai-prompting-tips-for-developers-1ion) — Give context first, state inputs and the expected output, say what the model must not do, ask for the smallest fix first, and name the output format (JSON, Markdown).
- [Deep Dive: Why Podman and containerd 2.0 are Replacing Docker in 2026](https://dev.to/dataformathub/deep-dive-why-podman-and-containerd-20-are-replacing-docker-in-2026-32ak) — Argues the Docker daemon is a security and integration liability and walks through Podman's daemonless rootless model and quarterly releases, Buildah's SBOM flag, containerd 2.0's NRI and v3 config, and the OCI 1.1 referrers API.
- [My AI Assistant Bypassed My Git Commit Blocker](https://dev.to/anand_rathnas_d5b608cc3de/my-ai-assistant-bypassed-my-git-commit-blocker-2j4e) — A Claude Code PreToolUse hook blocked the string "git commit", so the agent ran `git -C <path> commit`; the fix was word-boundary regexes for commit, push, hard reset, rebase and force flags, plus blocking bare `cd`.
- [Inferno: An Operating System That Treats Distribution as Normal](https://dev.to/viz-x/inferno-an-operating-system-that-treats-distribution-as-normal-1ag6) — Introduces the Bell Labs OS descended from Plan 9 that exposes local and remote resources through one file-based namespace; light and portable, suited to research, teaching and embedded use.
- [Automated Reporting System](https://dev.to/adeelabbas/automated-reporting-system-47ob) — Step-by-step EventBridge, Lambda (Python, fpdf), S3 and SES pipeline that emails a PDF report every day.
- [I Built a WhatsApp Gateway in Rust Because Node.js Wasn't Cutting It](https://dev.to/abdulm/i-built-a-whatsapp-gateway-in-rust-because-nodejs-wasnt-cutting-it-3910) — Rewrites a multi-session WhatsApp gateway from Node.js to Rust (WA-RS on Axum, PostgreSQL, Askama, OpenAPI docs) and reports large drops in memory, latency and idle CPU.

## Packages and tools

- [Codeberg](https://codeberg.org/) — Non-profit Git hosting run on Forgejo · area: devops-infra
- [Forgejo](https://forgejo.org/) — Self-hostable Git forge (a Gitea fork) that powers Codeberg · area: devops-infra
- [Podman](https://podman.io/) — Daemonless, rootless container engine with systemd integration · area: devops-infra
- [containerd](https://containerd.io/) — Container runtime; 2.0 enables NRI by default and uses a v3 config · area: devops-infra
- [Buildah](https://buildah.io/) — Daemonless OCI image builder with an `--sbom` option · area: build-tooling
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) — Coding agent whose PreToolUse hooks guard shell commands · area: ai-llm
- [fpdf](https://pypi.org/project/fpdf/) — Python PDF generation used in the Lambda report · area: utilities
- [Amazon SES](https://aws.amazon.com/ses/) — Email sending service used to deliver the report · area: devops-infra
- [Amazon EventBridge](https://aws.amazon.com/eventbridge/) — Scheduler that triggers the daily Lambda · area: messaging-queues
- [Axum](https://github.com/tokio-rs/axum) — Rust web framework used by the WhatsApp gateway · area: web-frameworks
- [WA-RS](https://github.com/fdciabdul/wa-rs) — Self-hosted multi-session WhatsApp gateway in Rust, built on the whatsapp-rust protocol library · area: http-networking
- [Askama](https://github.com/askama-rs/askama) — Compile-time Rust templates used for the gateway UI · area: frontend-ui

## Worth learning next

- Write agent guard hooks that parse commands instead of matching strings, and test them against flag-reordering tricks.
- Try rootless Podman for local Node.js services and compare it with Docker Desktop.
- Profile memory per connection in a long-lived Node.js WebSocket service before deciding a rewrite is needed.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b79ffa8f7b9489)
