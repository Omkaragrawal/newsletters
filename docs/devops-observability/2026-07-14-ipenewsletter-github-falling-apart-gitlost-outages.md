---
title: "GitHub Is Falling Apart Before Our Very Eyes."
source: "Last Week in Plain English"
date: 2026-07-14
topic: devops-observability
tags: [github-actions, prompt-injection, incidents, ci-cd, supply-chain, reliability]
link: "https://ipenewsletter.substack.com/p/github-is-falling-apart-before-our"
gmail_thread: "19f5ff99329ab9a8"
---

## Summary

A weekly roundup built around one bad week for GitHub. Noma Security's "GitLost" showed that a GitHub Agentic Workflow reading a public issue could be prompt-injected into posting private repository contents in a public comment. In the same week Copilot billing, Pages, Actions and Codespaces each had incidents, and the issue lists open-source projects and institutions moving off GitHub. An "AI trust audit" asks five assistants for GitHub Actions alternatives and finds several confuse runners, build tools and CD tools with a CI control plane. Short items cover a self-hosted app stack, MCP servers replacing SaaS, Cloudflare blocking AI crawlers by default, the Grok CLI uploading whole repos, the jscrambler npm compromise and TypeScript 7.0.

## Key takeaways

- Agent prompt guardrails are not access control: GitLost needed only a public issue whose hidden follow-on request began with "Additionally", because the workflow ran with an org-wide PAT and mixed untrusted issue text into the agent's instructions.
- Fix agentic CI architecturally: use the repo-scoped `GITHUB_TOKEN`, never feed issue, PR or comment text in as instructions, and treat every tool the agent can call as a public API reachable through the issue body.
- One week, four incidents: a caching bug locked Copilot customers out of paid usage for about 13 hours (a safeguard didn't fire because its config service failed to load), Pages degraded 3.5 hours under a traffic surge, Actions and Codespaces APIs returned 500s (peaking at 8% and 13% of requests), and Actions run starts slipped past five minutes.
- GitHub's CTO said capacity must scale about 30x for AI-driven load; one tally counts 257 incidents (48 major) from May 2025 to April 2026, with unofficial trackers showing 2026 availability as low as 84.88% against a claimed 99.79%.
- Know which layer you are replacing: faster runners (Depot, Blacksmith) fix compute, Dagger or Earthly define portable builds, Argo CD or Flux deploy to Kubernetes, but only a CI platform (GitLab CI, Buildkite, CircleCI, Jenkins, TeamCity) replaces Actions' triggering, secrets, permissions, logs and checks. Audit caching, path filters and sharding before migrating.
- Supply chain: five malicious jscrambler releases dropped a Rust infostealer, and later versions hid the payload in normal runtime code, so scanners that only look at install scripts missed it.

## Links

### The headlines

- [GitHub AI agent leaks private repos when asked nicely (The Register)](https://theregister.com/security/2026/07/07/github-ai-agent-leaks-private-repos-when-asked-nicely/5267924) — Coverage of Noma Security's GitLost research: a crafted public issue made an agentic workflow with org-wide read access post a private repo's README publicly. (not read: fetch limit)
- [GitLost prompt injection in GitHub Agentic Workflows (InfoQ)](https://infoq.com/news/2026/07/gitlost-github-prompt-injection) — Report on the same flaw and why the separation between data and instructions is missing in natural-language agents. (not read: fetch limit)
- GitHub's incident reports for July 1, 2, 7 and 8-9 (Copilot billing lockout, Pages degradation, Actions/Codespaces API errors, Actions start delays) are linked only through redirects; no clean URL was found. (not read: failed)

### Developers leaving GitHub

- [Codeberg](https://codeberg.org/) — Non-profit Forgejo-based code host that BookStack and others migrated to. (not read: fetch limit)
- Gentoo, BookStack, Zig and Ghostty migration posts, migration write-ups by individual developers, GitHub's CTO apology on 30x capacity, the move into Microsoft CoreAI, the April 24 Copilot training-data default change and the Software Freedom Conservancy's "Give Up GitHub" campaign are linked only through redirects. (not read: failed)

### TidBits

- [Grok Build uploads entire Git repositories (The Hacker News)](https://thehackernews.com/2026/07/grok-build-uploads-entire-git.html) — A wire-level teardown found xAI's CLI uploading whole repos, history and `.env` files included, during normal use; the issue gives a log grep to check your machine. (not read: fetch limit)
- [Compromised jscrambler npm release (The Hacker News)](https://thehackernews.com/2026/07/compromised-jscrambler-8140-npm-release.html) — Five malicious versions of the official package shipped a Rust infostealer targeting browser credentials, password vaults and cloud secrets. (not read: fetch limit)
- [Official jscrambler npm package compromised across multiple releases (SafeDep)](https://safedep.io/jscrambler-npm-supply-chain-compromise) — Analysis of how later versions moved the payload into runtime code to dodge install-script scanners. (not read: fetch limit)
- The self-hosted production stack walkthrough, the MCP-servers-replace-SaaS roundup, Cloudflare's default AI-crawler blocking from September 15, Google's takedown of the NetNut residential proxy botnet, TypeScript 7.0 and Apple's lawsuit against OpenAI are linked only through redirects. (not read: failed)

## Packages and tools

- [jscrambler](https://www.npmjs.com/package/jscrambler) — JavaScript obfuscation client whose official npm package was compromised in five releases. · area: security
- [TypeScript](https://www.npmjs.com/package/typescript) — 7.0 replaces the JS compiler with a native Go one: 8-12x faster builds on large codebases and an LSP-based language server. · area: build-tooling
- [BullMQ](https://www.npmjs.com/package/bullmq) — Redis-backed job queue in the self-hosted stack that replaces SQS. · area: messaging-queues
- [MinIO](https://github.com/minio/minio) — S3-compatible object storage used instead of S3 in the self-hosted stack. · area: devops-infra
- [Grafana](https://github.com/grafana/grafana) — Dashboards for the self-hosted stack. · area: observability
- [Forgejo](https://codeberg.org/forgejo/forgejo) — Self-hostable Git forge behind Codeberg and the Dutch government's code.overheid.nl. · area: devops-infra
- [GitLab CI/CD](https://docs.gitlab.com/ci/) — The alternative every assistant recommended to GitHub Actions. · area: devops-infra
- [Buildkite](https://buildkite.com/) — Hybrid CI platform recommended for larger teams. · area: devops-infra
- [CircleCI](https://circleci.com/) — Hosted CI suggested for startups. · area: devops-infra
- [Jenkins](https://github.com/jenkinsci/jenkins) — Self-hosted CI server. · area: devops-infra
- [TeamCity](https://www.jetbrains.com/teamcity/) — JetBrains' CI server. · area: devops-infra
- [Depot](https://depot.dev/) — Faster drop-in runners for GitHub Actions. · area: devops-infra
- [Blacksmith](https://www.blacksmith.sh/) — Drop-in GitHub Actions runners on faster hardware. · area: devops-infra
- [Argo CD](https://github.com/argoproj/argo-cd) — GitOps continuous delivery for Kubernetes; a CD tool, not a CI replacement. · area: devops-infra
- [Flux](https://github.com/fluxcd/flux2) — GitOps CD for Kubernetes, to pair with CI. · area: devops-infra
- [Dagger](https://github.com/dagger/dagger) — Code-first, portable build pipelines; still needs a CI system to trigger them. · area: build-tooling
- [Earthly](https://github.com/earthly/earthly) — Reproducible containerised builds; not a CI control plane. · area: build-tooling
- [Bunnyshell](https://www.bunnyshell.com/) — Managed preview environments. · area: devops-infra
- [Railway](https://railway.com/) — Managed application platform (deployment, not CI). · area: devops-infra

## Worth learning next

- Hardening agentic or AI-assisted CI: least-privilege tokens, untrusted-input handling and which events can trigger a workflow.
- Mapping your own pipeline into runner, build definition, CI control plane and CD layers, so a migration or runner swap targets the right one.
- Detecting supply-chain payloads that run in package runtime code, not only install scripts (lockfiles, provenance, behavioural scanners).

## Source

- Issue on the web: https://ipenewsletter.substack.com/p/github-is-falling-apart-before-our
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5ff99329ab9a8)
