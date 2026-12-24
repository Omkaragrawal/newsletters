---
title: "Engineering Is No Longer a Craft"
source: "The New Stack"
date: 2026-02-13
topic: llm-usage
tags: [digest, coding-agents, spec-driven-development, developer-tools, kubernetes]
link: ""
gmail_thread: "19c574ee33bd1e64"
---

## Summary

The New Stack's weekly issue 507 centres on the shift from writing code to orchestrating coding agents. It quotes Andrej Karpathy saying that by default you no longer write code directly most of the time but direct and oversee agents, and reports former GitHub CEO Thomas Dohmke's launch of Entire, an open-source developer platform built around specifications, reasoning, session logs and intent instead of a file browser over a Git repo. A Makers episode with GitLab's CEO argues coding was never the real bottleneck, so agents must cover the whole SDLC with good context. Reader favourites cover the declining role of the IDE, the Jule systems language, Kubernetes retiring Ingress NGINX, the GSD workflow for Claude Code, and Docker versus Nix for reproducible builds. Event promos and the partner spotlight are left out.

## Key takeaways

- Faster code generation doesn't speed up delivery on its own: review, testing, security and deployment were already the bottleneck, so agent platforms (GitLab Duo Agent Platform and others) aim at the whole lifecycle and at giving agents the right context.
- The unit of work is moving from files to intent: Dohmke's Entire treats specs, reasoning traces and agent session logs as first-class artefacts, which suggests keeping specs and agent transcripts in or next to the repo.
- In agent-first workflows the IDE becomes a place to verify and review rather than to type, so review tooling and tests matter more than editor features.
- Kubernetes retires Ingress NGINX in March 2026 with no drop-in replacement; clusters relying on it need a migration plan (Gateway API or another controller) now.
- Nix (made friendlier by Flox) gives byte-for-byte reproducible dependency sets that Docker images alone don't guarantee; worth knowing when "works on my machine" bugs come from base-image drift.

## Links

- [Vibe coding is passé: Karpathy has a new name for the future of software](https://thenewstack.io/vibe-coding-is-passe-karpathy-has-a-new-name-for-the-future-of-software/) — The story behind the quote: Karpathy on moving from typing code to orchestrating agents and acting as their oversight. (not read: fetch limit)
- [GitLab CEO on why AI isn't helping enterprise ship code faster](https://thenewstack.io/gitlab-ceo-on-why-ai-isnt-helping-enterprise-ship-code-faster/) — Makers episode with Bill Staples on why coding was never the bottleneck, the newly GA Duo Agent Platform for the full SDLC, and context as the key to enterprise agents. (not read: fetch limit)
- Thomas Dohmke interview on Entire — Dohmke describes Entire, an open-source platform built around specifications, reasoning, session logs, intent and outcomes rather than files and folders. (not read: link not resolved)
- [IDEcline: How the world's most powerful coding tools became second-class citizens overnight](https://thenewstack.io/ide-vs-desktop-agent/) — Argues that in agent-first work software is verified and reviewed rather than written in the IDE, so desktop agents are displacing IDEs as the main tool. (not read: fetch limit)
- [Memory-safe Jule language emerges as a C/C++ alternative](https://thenewstack.io/jule-open-source-programming-language/) — Jule, an open-source systems language mixing Go-like simplicity with C-level performance, C/C++ interop and compile-time safety checks. (not read: fetch limit)
- [Why Kubernetes is retiring Ingress NGINX](https://thenewstack.io/kubernetes-to-retire-ingress-nginx/) — Ingress NGINX is being retired in March 2026 with no drop-in replacement, so teams need to plan migrations now. (not read: fetch limit)
- [How GSD turns Claude into a self-steering developer](https://thenewstack.io/openclaw-gsd/) — The GSD (Get Shit Done) workflow for Claude Code, framed against OpenClaw, showing how much further agents go than entrenched digital assistants. (not read: fetch limit)
- [Docker versus Nix: The quest for true reproducibility](https://thenewstack.io/docker-versus-nix-the-quest-for-true-reproducibility/) — How Flox has simplified Nix enough to pitch it as a Docker alternative on Kubernetes with finer-grained dependency control. (not read: fetch limit)

## Packages and tools

- [GitLab Duo Agent Platform](https://about.gitlab.com/gitlab-duo/) — GitLab's agent platform for automating work across the SDLC, now generally available. · area: ai-llm
- [Jule](https://github.com/julelang/jule) — Open-source, memory-safe systems language with C/C++ interop. · area: runtime
- [ingress-nginx](https://github.com/kubernetes/ingress-nginx) — The NGINX-based Kubernetes ingress controller being retired in March 2026. · area: devops-infra
- [Get Shit Done (GSD)](https://github.com/gsd-build/get-shit-done) — Spec-driven workflow and slash commands that keep Claude Code on track across long tasks. · area: ai-llm
- [Nix](https://nixos.org) — Purely functional package manager for reproducible builds and environments. · area: devops-infra
- [Flox](https://flox.dev) — Developer-friendly layer over Nix for reproducible environments, positioned as a container alternative. · area: devops-infra

## Worth learning next

- Gateway API on Kubernetes as the successor to Ingress, and how to migrate an NGINX-based ingress.
- Spec-driven agent workflows (GSD, specs in the repo) for larger features with Claude Code.
- Reproducible builds: pinning base images and lockfiles in Docker versus Nix's approach.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c574ee33bd1e64)
