---
title: "Software factories and code reviews with Harjot Gill"
source: "The Pragmatic Engineer"
date: 2026-11-18
topic: llm-usage
tags: [coding-agents, code-review, ai-cost, formal-methods, feature-flags]
link: "https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews"
gmail_thread: "1a1efddf4afac41c"
---

## Summary

Podcast write-up with CodeRabbit's CEO, who shipped over 5,000 agent-generated PRs in a month while spending roughly $250K/month on AI. It covers what that work was (largely "janitorial" infra work, plus larger builds like a Rust WAL on object storage and a home-grown CI), why he thinks per-PR human review is giving way to reviewing plans and releases, and the verification layers agents need. The host notes this is an outlier; typical AI spend is $200-2,000 per developer per month.

## Key takeaways

- Agents need ways to "hill climb" by verifying their own work: formal models (TLA+, Lean) that found races review missed, deterministic simulation harnesses fuzzing interleavings, emulated third-party APIs, real dev environments, and agent-watched staged rollouts behind feature flags.
- Review shifts from individual PRs to plans and releases (batches of PRs).
- Trust with accountability: a "review exempt" list of engineers who can ship unreviewed, with strikes when their change causes an outage and loss of exemption after enough strikes.
- Fine-tuning their own review models stopped being worth it because frontier models improve faster.
- Big AI spend can be justified as R&D where speed to market is the product; most companies with fixed customer bases can't justify it.
- Hiring signals they look for: agency, breadth, systems thinking; running many agents in parallel resembles managing units in a strategy game. Watch for burnout and disturbed sleep from nudging agents at night.

## Links

### Takeaways

- [Write-ahead logging](https://en.wikipedia.org/wiki/Write-ahead_logging) — Wikipedia background on write-ahead logs, relevant to the Rust WAL on object storage that CodeRabbit's agents built (summary from the article)

### References and mentions

- [The Black Swan](https://www.penguinrandomhouse.com/books/176226/the-black-swan-second-edition-by-nassim-nicholas-taleb/) — Nassim Nicholas Taleb's book on rare, high-impact events, Harjot's book recommendation (summary from the article)
- [Harjot Gill on ~3,000 PRs and token spend](https://x.com/harjotsgill/status/2107961503173472317) — His post sharing PR counts and token spend from running agents at scale (summary from the article)
- [coderabbitai/dotfiles](https://github.com/coderabbitai/dotfiles) — Harjot's development environment configs for macOS and Linux built around Zsh, tmux, Neovim and Homebrew, managed with chezmoi and tuned for CodeRabbit's stack and AI-assisted editing.
- [Tesla FSD](https://www.tesla.com/fsd) — Tesla's supervised Full Self-Driving, mentioned as an analogy for supervised autonomy (summary from the article)
- [Alcatel-Lucent](https://en.wikipedia.org/wiki/Alcatel-Lucent) — Wikipedia entry for the telecom equipment company from Harjot's early career (summary from the article)
- [Git at any scale](https://cursor.com/blog/git-at-any-scale) — Cursor explains why Git's packfile-based design resists distributed filesystems and object stores, then introduces Continuity, which writes every push to a write-ahead log on S3 so replicas stay consistent and reads scale out; it underpins Cursor's Origin hosting.
- [What is SOC 2 compliance?](https://www.paloaltonetworks.com/cyberpedia/soc-2) — Palo Alto Networks' explainer on the SOC 2 security audit standard, relevant to how much infra work compliance creates (summary from the article)
- [Jake Runzer on the Railway incident](https://x.com/jakerunzer/status/2117474337682780643) — A post about the Railway security incident, referenced in the discussion (summary from the article)
- [Harjot Gill on weekly commits and CI capacity](https://x.com/harjotsgill/status/2114823385872224373) — His post with a weekly commits chart and the CI capacity problems agent output caused (summary from the article)
- [Harjot Gill on seed rounds](https://x.com/harjotsgill/status/2115932303528747189) — His post on what CodeRabbit sees in startups raising $8M+ seed rounds (summary from the article)
- [Why We Sleep](https://www.amazon.com/dp/1501144324) — Matthew Walker's book on sleep, mentioned in the burnout discussion (summary from the article)
- [Polyphasic sleep](https://en.wikipedia.org/wiki/Polyphasic_sleep) — Wikipedia entry on splitting sleep into several periods a day (summary from the article)
- [Harjot Gill on burnout](https://x.com/harjotsgill/status/1956001908147282390) — His post on burnout as a third-time founder (summary from the article)
- [eBPF](https://ebpf.io) — The Linux kernel technology for running sandboxed programs, mentioned alongside his earlier observability startup Netsil (summary from the article)
- [Tabnine](https://en.wikipedia.org/wiki/Tabnine) — Wikipedia entry for the early AI code completion tool (summary from the article)
- [TLA+](https://lamport.azurewebsites.net/tla/tla.html) — Leslie Lamport's formal specification language, used in CodeRabbit's formal-methods experiments for verifying agent output (summary from the article)

## Packages and tools

- [CodeRabbit](https://www.coderabbit.ai) — AI code review platform run by the guest · area: ai-llm
- [Codex](https://chatgpt.com/codex) — OpenAI's coding agent used in CodeRabbit's agent workflows · area: ai-llm
- [Claude Opus](https://www.anthropic.com/claude/opus) — Anthropic's top model tier, used heavily in the agent work · area: ai-llm
- [Claude Code](https://claude.com/product/claude-code) — Anthropic's CLI coding agent · area: ai-llm
- [Neovim](https://neovim.io) — Terminal editor Harjot mostly used before agents · area: cli-terminal
- [New Relic](https://newrelic.com) — Application performance monitoring platform, mentioned in his observability background · area: observability
- [AppDynamics](https://en.wikipedia.org/wiki/AppDynamics) — APM vendor, mentioned in the same history · area: observability
- [FluxNinja](https://www.fluxninja.com) — His previous startup, focused on load management and rate limiting · area: observability
- [GitHub Copilot](https://github.com/features/copilot) — AI autocomplete and agent, mentioned as the early autocompletion era · area: ai-llm
- [LTX](https://github.com/superfly/ltx) — Fly.io's file format for SQLite transaction replication · area: databases-orms
- [Effect](https://www.npmjs.com/package/effect) — TypeScript library for typed, composable effects and error handling · area: utilities
- [XState](https://www.npmjs.com/package/xstate) — State machine and statechart library for JavaScript and TypeScript · area: utilities
- [OrbStack](https://orbstack.dev) — Fast Docker and Linux VM runtime for macOS · area: devops-infra
- [Snyk](https://snyk.io) — Security scanning for code and dependencies, named as one verification layer · area: security
- [SonarSource](https://www.sonarsource.com) — Static code quality and security analysis tools · area: security
- [Lean](https://lean-lang.org) — Theorem prover and language used in formal-method experiments · area: testing
- [Spotify Confidence](https://confidence.spotify.com) — Feature flagging and experimentation platform, mentioned for safe releases · area: devops-infra
- [Datadog](https://www.datadoghq.com) — Monitoring platform named in the verification and release discussion · area: observability
- [Devin](https://devin.ai) — Cognition's autonomous coding agent, mentioned in the agent landscape · area: ai-llm
- [Bun](https://www.npmjs.com/package/bun) — Fast JavaScript runtime and toolkit, mentioned in the references · area: runtime

## Worth learning next

- Deterministic simulation testing and property-based testing for concurrent Node.js code.
- Progressive delivery with feature flags plus automated rollout health checks.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1efddf4afac41c)
