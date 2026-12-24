---
title: "An 8-foot keyboard, Kubernetes on scrap hardware, a RAG that miscounts and more!"
source: "DEV Community Newsletter"
date: 2026-08-05
topic: kubernetes
tags: [kubernetes, bare-metal, etcd, rag, durable-execution, passkeys]
link: "https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-4pk2"
gmail_thread: "19fcfd6aaddd0d5b"
---

## Summary

DEV's weekly newsletter with its top 7 posts: a $200 bare-metal Kubernetes cluster built from scrap hardware, nine months of AI-attribution commit trailers finally analysed, a Temporal-backed Wordle booth demo on an 8-foot keyboard, a code read of three terminal-sharing tools, passkeys explained, a chat app whose model replies with live HTML, and a RAG copilot that gave a confidently wrong count. The rest of the mail is community challenges and a "wins of the week" thread.

## Key takeaways

- etcd kills SD cards: its constant small random writes wear out flash built for large sequential writes, so run Kubernetes nodes (especially the control plane) on SSDs and back up etcd.
- Never let an LLM count from retrieved results: the copilot said 27 because it counted capped, deduplicated, permission-filtered cards while the database total was 84; carry the authoritative count in its own state field and let the model only phrase it.
- In a durable-execution app, model the durable part first: one Temporal Workflow per game session, guesses as Updates, side effects as Activities, reads as Queries, so the UI can crash or change without losing state.
- Terminal sharing is a PTY on the host streamed over WebSockets; relay-based tools (TermPair, sshx) keep the key in the URL fragment so the relay cannot decrypt the traffic, while ttyd is plaintext by default.
- Passkeys sign a server challenge with a device-held private key, so nothing secret is sent; losing the device is recoverable through synced keychains or a backup FIDO2 key.
- Data you collect but never read is waste: nine months of AI-attribution trailers only became useful once a GitHub Action scored them (about 66% AI-written by lines across 158 commits).
- Letting a model stream raw HTML/JS straight into the DOM makes rich UI easy but leaves prompt injection risk unless the output is sandboxed.

## Links

- [I Run Bare-Metal Kubernetes on $200 of Scrap Hardware](https://dev.to/le_beltagy/i-run-bare-metal-kubernetes-on-200-of-scrap-hardware-and-why-i-burned-3-sd-cards-learning-34cb) — A 4-node cluster (Dell OptiPlex control plane plus three Raspberry Pi 4 workers on USB SSDs) running Talos Linux, Cilium, Longhorn, MetalLB, ArgoCD and Prometheus/Grafana; covers why etcd destroyed three SD cards, backing up etcd, limiting storage replicas and testing network policies before enforcing them.
- [Nine Months of Nagging, Zero Reading](https://dev.to/anchildress1/nine-months-of-nagging-zero-reading-2fgc) — The author had a commit hook enforce AI-attribution Git trailers for nine months but never read them; a new GitHub Action weights each trailer by lines changed and shows about 66% AI attribution.
- [I had two weeks, an 8-foot keyboard, and a Wordle Workflow](https://dev.to/temporalio/i-had-two-weeks-an-8-foot-keyboard-and-a-wordle-workflow-15h) — Building "Durable Wordle" for a conference booth with all game state in Temporal; lessons on modelling the durable core first and on real users finding error paths you missed.
- [How terminal-sharing tools put your shell in a browser](https://dev.to/lovestaco/how-terminal-sharing-tools-put-your-shell-in-a-browser-328) — Compares ttyd, TermPair and sshx: all forward PTY bytes over WebSockets, but differ in whether a relay sits in the middle and how traffic is encrypted.
- [Passkeys Explained Simply](https://dev.to/thomasbnt/passkeys-explained-simply-52jk) — Key-pair login where the site stores only the public key; explains recovery through iCloud Keychain or Google Account sync, or a hardware security key.
- [I Built a Chat App That Rewrites Its Own UI in Real Time](https://dev.to/varshithvhegde/i-built-a-chat-app-that-rewrites-its-own-ui-in-real-time-21m5) — FlowChat, a multi-user chat on Cloudflare Workers and Durable Objects where the model streams HTML, CSS and JS that becomes live UI, not sandboxed in an iframe.
- [Your RAG copilot can't count — stop letting it try](https://dev.to/rdiegoss/your-rag-copilot-cant-count-stop-letting-it-try-2ie3) — Post-mortem of a LangGraph copilot on Bedrock that reported 27 documents instead of 84, and the fix of passing the database's total to both the model and the UI.

## Packages and tools

- [Talos Linux](https://github.com/siderolabs/talos) — Immutable, API-managed Linux distribution for Kubernetes · area: devops-infra
- [Cilium](https://github.com/cilium/cilium) — eBPF-based Kubernetes CNI with network policy · area: devops-infra
- [Longhorn](https://github.com/longhorn/longhorn) — Distributed block storage for Kubernetes · area: devops-infra
- [MetalLB](https://github.com/metallb/metallb) — LoadBalancer services for bare-metal Kubernetes · area: devops-infra
- [Argo CD](https://github.com/argoproj/argo-cd) — GitOps continuous delivery for Kubernetes · area: devops-infra
- [Temporal](https://github.com/temporalio/temporal) — Durable execution platform (Workflows, Activities, Updates, Queries) · area: devops-infra
- [ttyd](https://github.com/tsl0922/ttyd) — Share a terminal over the web from a single C server · area: cli-terminal
- [TermPair](https://github.com/cs01/termpair) — End-to-end encrypted terminal sharing through a relay · area: cli-terminal
- [sshx](https://github.com/ekzhang/sshx) — Collaborative, encrypted terminal sharing in the browser · area: cli-terminal
- [LangGraph](https://github.com/langchain-ai/langgraph) — Stateful agent graph framework used by the RAG copilot · area: ai-llm
- [better-auth](https://www.npmjs.com/package/better-auth) — TypeScript authentication library used for FlowChat's optional login · area: security

## Worth learning next

- etcd's storage needs (fsync latency, SSDs) and backup/restore, for running Kubernetes yourself.
- Temporal's Workflow, Activity and Update model compared with an outbox plus Kafka consumers in Node.js.
- Deterministic aggregates in RAG: pass computed numbers as tool output rather than asking the model to count.

## Source

- Issue on the web: https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-4pk2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fcfd6aaddd0d5b)
