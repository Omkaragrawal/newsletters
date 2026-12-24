---
title: "Week in Review: Happy New Year, TNS Readers!"
source: "The New Stack"
date: 2026-01-02
topic: kubernetes
tags: [kubernetes, mcp, api-design, docker, javascript-ecosystem, digest]
link: ""
gmail_thread: "19b7f0a03bffddf7"
---

## Summary

The New Stack's first weekly review of 2026 (issue 501) rounds up the year-end reader favourites: Kubernetes 1.35 with in-place pod resizing going stable, a production pattern for remote MCP servers on EKS, Docker making its Hardened Images free, an API-design post-mortem built around a "3 a.m. test", Martin Fowler on treating LLMs as nondeterministic computing, a case for Postgres as the base of AI apps, an end-to-end observability framework, and the JavaScript and agentic-development trends of 2025 going into 2026. The rest is a Makers episode on running AI workloads on Arm CPUs, an ebook offer and webinar promos.

## Key takeaways

- Kubernetes 1.35 ships 60 enhancements with 17 graduating to stable, including in-place vertical scaling of pod CPU and memory without restarts (KEP 1287); KYAML is beta, gang scheduling and mutable resources for suspended Jobs are alpha, Ingress NGINX is being retired in favour of Gateway API and cgroup v1 is on its way out.
- The "3 a.m. test" for APIs: one failed database replica with no fallback cascaded to three services and cost $14,000 in SLA credits; design for partial failure (circuit breakers, fallbacks, degraded responses), require idempotency keys on mutating endpoints, put the version in the URL so it shows in logs, add tiered rate limits with `Retry-After` early, and alert at about a 1% error rate.
- Run MCP tools as remote services: one container per MCP server on EKS behind an ALB over HTTP, with ingress rules, network policies and per-tool IAM roles for isolation, and cluster-level logs, metrics and traces for debugging.
- Martin Fowler: treat AI-generated changes as untrusted contributions in small, reviewed slices, use LLMs heavily to understand legacy code, and learn the "tolerances" of a nondeterministic tool like a structural engineer does.
- Docker Hardened Images (200+ images) are now free to pull; paid tiers add SLA-backed CVE fixes, compliance support and five years of patches past upstream end of life. Docker claims 96% fewer vulnerabilities than typical base images.
- Not every AI step needs a GPU: small language models, classical ML models called as agent tools and latency-tolerant batch jobs can run on Arm CPUs (Google Axion C4A/N4A) for less.

## Links

### Tech talk

- [Martin Fowler on Preparing for AI's Nondeterministic Computing](https://thenewstack.io/martin-fowler-on-preparing-for-ais-nondeterministic-computing/) — Fowler argues LLMs are a new kind of nondeterministic computing rather than another abstraction layer; good for prototyping and for understanding legacy systems, but generated code needs small slices and close review, and engineers should learn where its precision ends.
- [Kubernetes 1.35 "Timbernetes" Introduces Vertical Scaling](https://thenewstack.io/kubernetes-1-35-timbernetes-introduces-vertical-scaling/) — Release roundup: in-place pod resource resizing goes GA, KYAML beta, gang scheduling and suspended-Job resource edits in alpha, Ingress NGINX retirement and cgroup v1 phase-out.
- [When Should JavaScript Devs Use the Power of WebAssembly?](https://thenewstack.io/when-should-javascript-devs-use-the-power-of-webassembly/) — Use Wasm next to JavaScript for CPU-heavy work (data processing, simulations, maths, video) and to reuse C++ or Rust libraries; keep DOM work, simple logic and I/O-bound flows in JavaScript.
- [Web Components Are the Comeback Nobody Saw Coming](https://thenewstack.io/web-components-are-the-comeback-nobody-saw-coming/) — Full browser support removed the need for polyfills, and framework-agnostic components suit micro-frontends and long-lived design systems as teams tire of heavy bundles and toolchains.

### Mic check

- [Do All Your AI Workloads Actually Require Expensive GPUs?](https://thenewstack.io/do-all-your-ai-workloads-actually-require-expensive-gpus/) — TNS Makers episode: small language models, classical ML tools called by agents and batch jobs without tight latency limits can run on Google's Arm-based Axion instances; Google claims twice the price-performance for N4A.

### Reader favourites

- [Why a 'Boring' Database Is Your Secret AI Superpower](https://thenewstack.io/why-a-boring-database-is-your-secret-ai-superpower/) — Argues the real AI bottleneck is a fragmented data stack and that consolidating relational data, JSON and vectors in Postgres means fewer moving parts and less lock-in.
- [An End-to-End Cloud Native Observability Framework](https://thenewstack.io/an-end-to-end-cloud-native-observability-framework/) — Three layers: OpenTelemetry traces through an OTel Collector that adds Kubernetes metadata, Fluentd logs and cloud metrics for the cluster, and CI/CD telemetry (failure trends, P95 durations) with ML log clustering for faster root cause.
- [Docker Sets Free the Hardened Container Images](https://thenewstack.io/dockers-sets-free-the-hardened-container-images/) — The whole hardened catalogue is free to download; enterprise and extended-support tiers add SLAs, compliance help and patches past end of life.
- [The 3 a.m. Call That Changed The Way I Design APIs](https://thenewstack.io/the-3-a-m-call-that-changed-the-way-i-design-apis/) — Post-mortem of a cascading outage at 50 million requests a day and the practices that came out of it: partial-failure design, idempotency keys, URL versioning, early rate limits and tight alerting.
- [Trends That Defined JavaScript in 2025](https://thenewstack.io/trends-that-defined-javascript-in-2025/) — A "post-React" turn to web standards (Hono, Remix 3 and others), signals as the shared reactivity model, compilers doing optimisation (React Compiler, Svelte 5 runes), VoidZero's Vite+ toolchain, and AI reaching the frontend through MCP and in-browser models.
- [5 Key Trends Shaping Agentic Development in 2026](https://thenewstack.io/5-key-trends-shaping-agentic-development-in-2026/) — Central management of MCP servers, background agent tasks on isolated branches, clearer CLI versus desktop roles, agents paying for services mid-task, and the limits of building on VS Code forks.
- [Scale LLM Tools With a Remote MCP Architecture on Kubernetes](https://thenewstack.io/scale-llm-tools-with-a-remote-mcp-architecture-on-kubernetes/) — Reference design: MCP servers as images in ECR running on EKS, reached over HTTP through an ALB, each isolated with its own IAM role and network rules, observed through cluster logging, metrics and tracing.

## Packages and tools

- [Kubernetes](https://kubernetes.io/) — 1.35 brings GA in-place pod resizing, KYAML beta and gang scheduling alpha · area: devops-infra
- [Gateway API](https://gateway-api.sigs.k8s.io/) — Kubernetes routing API replacing the retiring Ingress NGINX · area: devops-infra
- [Docker Hardened Images](https://www.docker.com/products/hardened-images/) — Prepatched, SBOM-ready base images, now free to pull · area: security
- [PostgreSQL](https://www.postgresql.org/) — Proposed single store for relational data, JSON and vectors in AI apps · area: databases-orms
- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/) — Receives traces and enriches them with Kubernetes metadata in the framework · area: observability
- [Fluentd](https://www.fluentd.org/) — Log collector for the cluster layer · area: observability
- [Model Context Protocol](https://modelcontextprotocol.io/) — Protocol for LLM tools, run as remote servers on EKS in the reference design · area: ai-llm
- [Amazon EKS](https://aws.amazon.com/eks/) — Managed Kubernetes hosting the remote MCP servers · area: devops-infra
- [Hono](https://www.npmjs.com/package/hono) — Web-standards framework named among 2025's post-React trend · area: web-frameworks
- [Vite+](https://viteplus.dev/) — VoidZero's unified toolchain bundling Rolldown, Oxlint, Vitest and Oxc · area: build-tooling
- [Google Axion](https://cloud.google.com/products/axion) — Arm-based CPUs (C4A, N4A instances) for GPU-free AI workloads · area: devops-infra

## Worth learning next

- Try in-place pod resizing on a Node.js deployment and see how the V8 heap limit reacts to a memory change without restart.
- Add idempotency keys and `Retry-After` rate limits to a payment or webhook API, then run the "3 a.m. test" on its runbook.
- Deploy one MCP server as a container behind an ingress with its own service account and network policy.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19b7f0a03bffddf7)
