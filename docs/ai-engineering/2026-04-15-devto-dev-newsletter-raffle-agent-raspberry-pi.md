---
title: "Rigging a Custom Raffle Agent, Self-Hosted AI on a Raspberry Pi, Why One Dev Crashed Their Mac Five Times Over, and more!"
source: "DEV Community"
date: 2026-04-15
topic: ai-engineering
tags: [ai-agents, human-in-the-loop, agent-memory, s3, digest]
link: "https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5e38"
gmail_thread: "19d911b7f15df987"
---

## Summary

DEV Community's weekly newsletter with its top 7 posts. The technical picks are an event raffle agent with live policy checks and human approvals that the author then tried to rig, a structured memory system for AI coding agents, a self-hosted agent runtime on a Raspberry Pi, and a hard-won way to mount the new AWS S3 Files service on macOS. The rest are discussion threads on reviewing AI-generated code and always-on burnout, plus personal posts on inclusive UX, small vibe-coded apps and job hunting with a disability.

## Key takeaways

- AWS S3 Files (a managed NFS layer over an S3 bucket) only runs on AWS compute; the macOS NFSv4.0 client panics on its NFSv4.2 responses. The working route is amazon-efs-utils inside an Amazon Linux Docker container (TLS, an NLB, `nodirects3read`), re-exported over WebDAV with WsgiDAV.
- When you build an agent that hands out something valuable, red-team it yourself: enforce policy outside the model and put a human approval on the payout step.
- Coding agents lose context between sessions; a structured, persisted memory (decisions, conventions, open tasks) saves real time and tokens.
- A self-hosted agent runtime fits on a Raspberry Pi when the model runs remotely and the device only orchestrates tools and state.

## Links

### Discussions

- [What code review process do you use for AI-generated code?](https://dev.to/manthanbhatt/what-code-review-process-do-you-use-for-ai-generated-code-4n4l) — Community thread comparing review practices for code written by AI assistants. (not read: fetch limit)
- [The Mental Cost of Always Being On as a Developer](https://dev.to/harsh2644/the-mental-cost-of-always-being-on-as-a-developer-2el4) — Discussion of burnout from constant availability and notifications. (not read: fetch limit)
- [What are your goals for the week? #174](https://dev.to/jarvisscript/what-are-your-goals-for-the-week-174-64d) — Weekly goals thread. (not read: fetch limit)

### Top 7 of the week

- [I Built an Agent to Run Live Event Raffles (then tried to rig it)](https://dev.to/kimmaida/i-built-an-agent-to-run-live-event-raffles-then-tried-to-rig-it-al5) — A real raffle agent with live policy enforcement and human-in-the-loop approvals, followed by the author's own attempts to break its security. (not read: fetch limit)
- [When Your UX Only Fits Two Sizes](https://dev.to/phalkmin/when-your-ux-only-fits-two-sizes-3a1e) — Argues that everyday design defaults quietly exclude users and inclusion belongs in the architecture. (not read: fetch limit)
- [My AI Agent Keeps Forgetting Everything](https://dev.to/snewhouse/my-ai-agent-keeps-forgetting-everything-3p2k) — Building a structured memory system for AI coding agents, driven by the cost of lost context. (not read: fetch limit)
- [I Built a Self-Hosted AI Agent That Runs on a Raspberry Pi](https://dev.to/thegdsks/i-built-a-self-hosted-ai-agent-that-runs-on-a-raspberry-pi-161e) — A self-hosted agent runtime on your own hardware, with lessons on control and the limits of cloud-only tools. (not read: fetch limit)
- [I Crashed My Mac 5 Times So You Don't Have To: Mounting S3 Files on macOS](https://dev.to/aws-heroes/i-crashed-my-mac-5-times-so-you-dont-have-to-mounting-s3-files-on-macos-3nmp) — Native NFS mounts of S3 Files kernel-panicked macOS because its NFSv4.0 client can't handle NFSv4.2; raw NFS and efs-proxy variants failed, and the fix runs efs-utils with TLS in a Docker container and re-exports the mount over WebDAV.
- [Unlocking Casual Fun: AI-Powered 'Vibe Coding' for Quick, Niche Apps](https://dev.to/maria_from_mlh/unlocking-casual-fun-ai-powered-vibe-coding-for-quick-niche-apps-ml5) — Using AI-assisted coding for small community tools that would not otherwise exist. (not read: fetch limit)
- [I'm a bit lost.](https://dev.to/hubedav/im-a-bit-lost-2dko) — A brain cancer survivor on job hunting and employers that avoid disability accommodations. (not read: fetch limit)

## Packages and tools

- [amazon-efs-utils](https://github.com/aws/efs-utils) — AWS mount helper for EFS/NFS with TLS; used in a container to mount S3 Files. · area: devops-infra
- [WsgiDAV](https://github.com/mar10/wsgidav) — Python WebDAV server; re-exports the container mount so macOS can open it as a folder. · area: devops-infra
- [s3files-mount](https://github.com/awsdataarchitect/s3files-mount) — The author's open-source setup for mounting S3 Files on macOS. · area: devops-infra

## Worth learning next

- How S3 Files compares with Mountpoint for S3 and EFS for shared file access from containers on AWS.
- Patterns for keeping agent policy checks and approvals outside the model (deterministic guards, approval queues).

## Source

- Issue on the web: https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5e38
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d911b7f15df987)
