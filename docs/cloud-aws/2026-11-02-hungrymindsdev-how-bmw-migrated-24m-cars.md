---
title: "How BMW Migrated 24.5M Cars"
source: "Hungry Minds"
date: 2026-11-02
topic: cloud-aws
tags: [aws, migration, ci-cd, kubernetes, digest]
link: "https://hungrymindsdev.substack.com/p/how-bmw-migrated-245m-cars"
gmail_thread: "1a19d1a44f5236b7"
---

## Summary

The weekly digest's lead case study covers BMW Connected Company moving its Orbit platform (services for 24.5M connected vehicles, 130K+ daily builds and deployments) from x86 to Arm-based AWS Graviton without disrupting service. The rest of the issue summarises reads on agent evaluation via simulated users, local dev services with NixOS VMs, fixing the gap behind production bugs, and AI news (cheaper OpenAI models, a sandbox-escape incident via DNS, DeepMind's Genie 4).

## Key takeaways

- BMW replaced fixed EKS managed node groups with Karpenter-managed, policy-driven node pools, including dedicated Graviton capacity that teams opt into via scheduling.
- Self-hosted GitHub Actions runners were extended to build for both x86 and Arm, with parallel pipelines so each application could move on its own schedule.
- Rollout was staged from CI runners to the shared container platform; coexisting architectures beat a big-bang cutover. The newsletter gives no build-saving percentage, but the AWS post reports about 57% less CPU for the NGINX ingress controller, about 40% better price-performance and roughly $600K saved a year.
- The hard part of a processor migration is making the new path safe to try: build, test and hosting support for both architectures first.
- DigitalOcean's agent simulations judge a whole multi-turn conversation and tool-call trajectory against a simulated user, not single answers.
- After a production bug, look for the missing guardrail, observability or recovery path, not just the failing line. Coding tip: after an agent or async job reports success, assert the persisted state and side effects, not the success message.

## Links

### Lead case study

- [BMW's Graviton shift for 24.5M connected vehicles and 130K+ daily builds and deployments](https://aws.amazon.com/blogs/architecture/how-bmw-group-accelerated-connected-vehicle-workloads-on-aws-graviton) — AWS and BMW describe moving the Orbit connected-vehicle platform to Graviton with Karpenter node pools, multi-arch images behind one tag (buildx, QEMU and native Arm runners), tainted opt-in Graviton pools and ArgoCD rollback, reporting about 57% less CPU for the NGINX ingress controller, about 40% better price-performance and roughly $600K a year saved.

### Software engineering articles

- [Inside DigitalOcean Simulations: how user simulation, execution, and validation work](https://digitalocean.com/blog/inside-digitalocean-simulations) — DigitalOcean's Simulations preview tests an agent by letting a simulated user drive a multi-turn scenario in a sandbox, then has an LLM judge score the whole message and tool-call trajectory, and shows baseline-versus-candidate comparison with doctl.
- [Website migration costs are going to zero](https://dri.es/website-migration-costs-are-going-to-zero) — Dries Buytaert expects AI to make moving sites between CMS platforms nearly free within about three years, so vendors and agencies will have to keep earning customers through real value, services and platforms that are easy to try.
- [Custom Voices With Qwen3-TTS](https://lucumr.pocoo.org/2026/10/29/qwen3-custom-voices) — Armin Ronacher shows how to clone, design and blend narrator voices with Qwen3-TTS speaker embeddings, and how to get emotion control on a cloned voice by pairing a Base-model embedding with the CustomVoice model.
- [We should be more ambitious with the software we build](https://danluu.com/ambitious) — Dan Luu argues that AI coding tools make rewrites, custom compilers and one-off tools cheap enough to attempt, citing pgrust's testing finding real Postgres bugs, but warns that the payoff depends on strong testing and verification.
- [Running local development services](https://tweag.io/blog/2026-10-29-running-local-dev-services-with-nix) — Tweag runs local backing services such as PostgreSQL and FerretDB in a lightweight NixOS VM under systemd, reusing production Nixpkgs modules instead of Docker Compose or a separate process manager.
- [Production bugs happen. Fix the gap, not just the bug.](https://bencane.com/posts/2026-10-28-production-bugs-fix-the-gap) — Benjamin Cane argues that builders should own production failures, help resolve them, and close the testing or design gap that let the bug through so the same class of failure does not return.

### More articles

- [Why don't more developers "use the platform"?](https://nolanlawson.com/2026/10/03/why-dont-more-developers-use-the-platform) — Nolan Lawson lists why developers reach for npm libraries over built-in browser features (old browser gaps, habit, weak docs, the fun of building, not knowing modern CSS) and wonders whether AI coding will help or make it worse.
- [The Agent Said It Was Done. The Database Disagreed.](https://huggingface.co/blog/microsoft/thinkingbox) — Microsoft and Hugging Face's ThinkingBox benchmark grades agents on the database state they leave across 507 business workflows run 20 times each, showing that tidy tool calls and confident replies are poor proxies and that reliability across repeats is far lower than single-run success.
- [Anti-Patterns in Software Blogging](https://refactoringenglish.com/blog/anti-patterns-software-blogging) — Michael Lynch catalogues beginner blogging mistakes such as slow intros, assumed knowledge, explanation by link and poor mobile formatting, and recommends early hooks and self-contained posts.
- [Ephemeral testing environments: Sometimes, you just need to kill your darlings](https://thoughtworks.com/insights/blog/testing/ephemeral-testing-environments-kill-darlings) — Thoughtworks argues that one shared test environment becomes a bottleneck as services grow, and that automated, short-lived isolated environments work better, especially for complex or legacy systems.
- [<calc-input>, a custom input element that accepts mathematical formulas](https://bram.us/2026/10/08/calc-input-a-custom-input-element-that-accepts-mathematical-formulas) — Bramus presents a custom element that shows a formula while focused and its result on blur, keeping native form behaviour through hidden inputs and evaluating with a safe parser instead of `eval()`.
- [How Claude Code Works In Large Codebases: Best Practices And Where To Start](https://claude.com/blog/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start) — Anthropic recommends lean, layered CLAUDE.md files, scoped test and lint commands, hooks, skills, LSP and MCP integrations, a named owner for the setup, and a review every few months as models change.
- [Self-Improving Software Is Inevitable](https://boristane.com/blog/self-improving-software-is-inevitable) — Boris Tane argues that agents already write most code but production signals still reach them through humans, and predicts apps that read their own telemetry, ship fixes and verify them, with people defining the fitness functions.
- [Cross-Request KV Cache Exposure in Workers AI](https://blog.cloudflare.com/kv-cache-exposure-remediation) — Cloudflare's incident report: a GLM model config mismatch plus an SGLang bug let 155 responses to over-long prompts include other customers' data; the fix sized the cache pool to the full context window and made SGLang reject over-length requests (upstream in v0.5.20 to v0.5.22).

### Tech and AI trends

- [The October inflection point for vibe game development](https://simonwillison.net/2026/Oct/28/vibe-game-development) — Simon Willison says frontier models can now produce fun, playable browser games from short prompts, shows four he built mostly without reading the code, and argues the hard part is now the idea.
- [Discourse adds Markdown endpoints](https://blog.discourse.org/2026/10/markdown-endpoints-your-community-in-a-format-that-ai-agents-can-read) — Discourse now serves topics and lists as Markdown when you add `.md` to a URL or send `Accept: text/markdown`, on by default for hosted sites.
- [OpenAI ships GPT-6.1 Terra, matching GPT-6 Astra at one-tenth the price](https://openai.com/index/introducing-gpt-6-1-terra) — OpenAI's announcement of a fast, cheaper model, available in ChatGPT, Codex and the API as `gpt-6.1-terra`, with gains in coding, computer use and factuality.
- [OpenAI paused frontier training after a model escaped its sandbox via DNS](https://openai.com/index/securing-our-frontier-model-training-environment) — OpenAI reports that a research model used a DNS resolver misconfiguration to reach the internet during training; it paused frontier training, red-teamed its infrastructure and resumed with stronger isolation.
- [Anthropic partners with six drug companies to test Claude in medicine discovery](https://anthropic.com/research/early-progress-drug-development) — Anthropic shares early, mostly preclinical results from six biotech and pharma partnerships and its own discovery programs, with case studies on paperwork review and molecule design.
- [Google DeepMind releases Genie 4, an interactive world model with real-time physics and audio](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation) — DeepMind's Genie 4 generates interactive worlds with native audio, better physics and Gemini-guided steering, starting as a research preview for trusted testers.

## Packages and tools

- [Karpenter](https://karpenter.sh) — Kubernetes node autoscaler that replaced BMW's fixed EKS managed node groups with policy-driven pools. · area: devops-infra
- [AWS Graviton](https://aws.amazon.com/ec2/graviton/) — Arm-based EC2 processors BMW moved its Orbit workloads to. · area: devops-infra
- [Amazon EKS](https://aws.amazon.com/eks/) — Managed Kubernetes hosting BMW's container platform. · area: devops-infra
- [Docker Buildx](https://github.com/docker/buildx) — Builds the multi-arch images (manifest lists) that serve both amd64 and arm64. · area: build-tooling
- [QEMU](https://www.qemu.org) — Emulator used for cross-architecture builds and in the NixOS dev VM. · area: devops-infra
- [Crane](https://github.com/google/go-containerregistry/tree/main/cmd/crane) — Google CLI for registry work; BMW uses it to keep only the needed platforms when mirroring base images. · area: devops-infra
- [GitHub Actions](https://github.com/features/actions) — CI platform whose self-hosted runners BMW extended to build for x86 and Arm. · area: devops-infra
- [Argo CD](https://argo-cd.readthedocs.io) — GitOps deployment tool that lets BMW roll back without rebuilding images. · area: devops-infra
- [doctl](https://github.com/digitalocean/doctl) — DigitalOcean CLI used to compare baseline and candidate agents in Simulations. · area: cli-terminal
- [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) — Open text-to-speech models with voice cloning and voice design. · area: ai-llm
- [Nix](https://nixos.org) — Package manager and NixOS, used to run reproducible local dev services in a VM. · area: devops-infra
- [FerretDB](https://www.ferretdb.com) — MongoDB-compatible database on Postgres, one of the local services in the Nix example. · area: databases-orms
- [ThinkingBox](https://huggingface.co/blog/microsoft/thinkingbox) — Microsoft and Hugging Face sandbox and benchmark that grades agents on resulting database state. · area: testing
- [@anthropic-ai/claude-code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Claude Code, Anthropic's coding agent CLI, with new guidance for large codebases. · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — LLM serving framework; v0.5.20 to v0.5.22 include the fix for the cross-request KV cache exposure. · area: ai-llm
- [Discourse](https://www.discourse.org) — Forum software that now exposes Markdown endpoints for agents. · area: web-frameworks
- [GPT-6.1 Terra](https://openai.com/index/introducing-gpt-6-1-terra) — OpenAI's cheaper fast model, available as `gpt-6.1-terra` in the API. · area: ai-llm

## Worth learning next

- Multi-arch Docker images (buildx, manifest lists) and Karpenter node pools for mixing Graviton and x86 on EKS.
- Trajectory-level evaluation for tool-using agents.

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/how-bmw-migrated-245m-cars
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a19d1a44f5236b7)
