---
title: "Claude Code cuts the fat"
source: "The New Stack"
date: 2026-12-12
topic: llm-usage
tags: [coding-agents, agent-harness, claude-code, token-costs, bun]
link: ""
gmail_thread: "1a26ae2a8a29031c"
---

## Summary

Weekly Update issue 550 is about trimming coding-agent harnesses. Anthropic cut most of Claude Code's system prompt with no loss on coding evals, a DeepMind engineer cut his agent to a single Bash tool, and MiniMax showed the same model burning very different token counts depending on the harness. Other items cover Claude Code compiled ahead of time with Bun, Cloudflare open-sourcing its inference engine, and Vercel's CTO arguing that the flood of CVEs is eroding the container as a black box.

## Key takeaways

- Less scaffolding often helps capable models: Anthropic removed more than 80% of Claude Code's system prompt with no measurable drop on coding evals, and in its toy test forced sub-agents and per-call review raised cost per task by about 55% and 89%. Re-check every harness rule with before-and-after evals when the model changes.
- Philipp Schmid cut an agent from 16 tools and about 12,400 tokens of instructions to one Bash tool and 574 tokens; Bash plus a media viewer averaged $2.33 per task versus $4.68 with dedicated filesystem tools. He ran each task once, so treat the numbers as directional.
- The harness can triple the token bill for the same model: MiniMax measured about 48M tokens per task in Claude Code versus about 21M in its own harness at near-identical scores. On-demand tool search, batched browser actions and programmatic tool calling were the savings.
- Claude Code stays in TypeScript but ships as an ahead-of-time compiled Bun binary (opt-in preview): roughly 40-50% less memory and up to 2x faster startup. Rewriting in Rust was not needed.
- Vercel plans to patch the open-source dependencies inside customer apps itself, arguing constant dependency patching means the app can't stay a sealed container.
- Finding vulnerabilities with AI is now cheap; fixing them safely (Broadcom across 1,800 Spring dependencies) still needs engineers.

## Links

- [Anthropic cut back Claude Code's prompt](https://thenewstack.io/anthropic-claude-harness-audit/) — Anthropic removed over 80% of Claude Code's system prompt without hurting evals and added a harness-audit command that flags legacy scaffolding (loop limits, forced sub-agents) and proposes diffs. Its toy support-desk test shows how much each unneeded pattern adds to cost; the right amount of scaffolding varies by model.
- [Stripping an agent harness back to Bash](https://thenewstack.io/bash-only-agent-harness/) — A DeepMind engineer replaced 16 tools with a single Bash tool and cut instructions from about 12,400 to 574 tokens; cost per task roughly halved with Bash plus a media viewer. Stronger models need fewer tools, so harness parts should be re-evaluated each release.
- [Amazon Ergo vs ChatGPT Astra](https://thenewstack.io/amazon-ergo-vs-chatgpt-astra/) — Hands-on comparison: similar results, but Ergo cost more and was slower. (not read: from issue text)
- [Qwen coding tests](https://thenewstack.io/qwen4-qwen38-coding-comparison/) — Coding comparison of two Qwen model versions with cost in mind. (not read: from issue text)
- [Proton's Lumo Code](https://thenewstack.io/proton-lumo-code-privacy/) — An open-source, privacy-focused alternative to Claude Code. (not read: from issue text)
- [Anthropic speeds up Claude Code without Rust](https://thenewstack.io/claude-code-bun-aot/) — Claude Code is now compiled to native code with Bun's experimental AOT compiler, skipping runtime warm-up. TNS measured launch time 0.34 s to 0.16 s and idle memory 167 MB to 104 MB on Linux; the new binaries ignore most BUN_OPTIONS flags and need a larger stack limit.
- [ServiceNow's protocol for agents to share what they learn](https://thenewstack.io/servicenow-craft-sharing-protocol/) — A way for agents to pass learned knowledge between each other. (not read: from issue text)
- [Google raises Gemini Decisions rate limits](https://thenewstack.io/gemini-decisions-limit-triples/) — Rate limits for the feature roughly tripled. (not read: from issue text)
- [Meta hands Velox to the Linux Foundation](https://thenewstack.io/meta-velox-linux-foundation/) — The data processing engine already used by Google, Microsoft and Nvidia moves to neutral governance. (not read: from issue text)
- [The container is dying, says Vercel's CTO](https://thenewstack.io/the-container-is-dying-says-vercels-cto-blame-the-flood-of-ai-found-cves/) — Malte Ubl argues automatic dependency updates require treating the app as less of a black box than a container allows; Vercel will take responsibility for patching open-source components in customers' apps, but not their own code.
- [Cloudflare open-sources its inference engine](https://thenewstack.io/cloudflare-infire-inference-engine/) — Cloudflare releases Infire as a reference implementation because keeping up with new model architectures took too much engineering time. (not read: from issue text)
- [US inference providers cash in on Chinese models](https://thenewstack.io/vercel-us-inference-chinese-models/) — Vercel AI Gateway data: US hosts took 96% of spending on Chinese open-weight models in November, up from 9% a year earlier. (not read: from issue text)
- [The same AI model used nearly 3x more tokens](https://thenewstack.io/minimax-harness-token-benchmark/) — MiniMax ran one model checkpoint through eight harnesses on 230 tasks; tokens per task ranged from about 17M (pi) to 48M (Claude Code) while scores stayed within noise. Run-to-run variation means single runs aren't conclusive.
- [Does your agent need an LLM to decide what to do next?](https://thenewstack.io/aws-decider-models-agents/) — AWS on small "decider" models that make an agent's routine judgment calls in one pass and return a confidence score code can act on. (not read: from issue text)
- [AI finds open-source vulnerabilities; fixing them is harder](https://thenewstack.io/broadcom-ai-vulnerability-remediation/) — Broadcom found flaws across 1,800 Spring dependencies with AI, but safe fixes still take human engineers. (not read: from issue text)
- [Making a platform agent-ready, per Webflow's CTO](https://thenewstack.io/webflow-agent-code-review/) — Releasing agent-written code safely needs risk scores, review agents and a smaller blast radius. (not read: from issue text)
- [ScyllaDB on where AI workloads break databases](https://thenewstack.io/ai-database-breaking-points/) — The biggest new database load is vibe-coded apps rather than agents; where databases break under them. (not read: from issue text)
- [DuckLake 1.1 and data lake metadata](https://thenewstack.io/ducklake-sql-lakehouse-metadata/) — Podcast: DuckLake keeps lakehouse metadata in a SQL database so queries know which Parquet files to read; 1.1 simplifies maintenance and fixes small files in streaming. (not read: from issue text)
- [Grafana on model reliability](https://thenewstack.io/grafana-observability-ai-models/) — Quote of the week: one correct demo is not reliability. (not read: from issue text)

## Packages and tools

- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent CLI; system prompt cut by over 80% and now shipped as an AOT-compiled Bun binary in preview. · area: ai-llm
- [Bun](https://bun.sh/) — JavaScript runtime whose experimental ahead-of-time compiler now builds Claude Code. · area: runtime
- [ripgrep](https://github.com/BurntSushi/ripgrep) — Fast recursive search; what a Bash-only agent uses to find code. · area: cli-terminal
- [Velox](https://github.com/facebookincubator/velox) — Composable data processing engine, moving to the Linux Foundation. · area: databases-orms
- [DuckLake](https://ducklake.select/) — Lakehouse format that keeps metadata in a SQL database; 1.1 shipped with DuckDB 2.0. · area: databases-orms
- [DuckDB](https://duckdb.org/) — In-process analytical SQL database. · area: databases-orms
- [ScyllaDB](https://www.scylladb.com/) — High-throughput Cassandra-compatible database. · area: databases-orms

## Worth learning next

- Audit your own agent setup (CLAUDE.md, custom tools, sub-agents) and measure cost per task before and after removing rules.
- Bun's compile and AOT options for shipping Node.js/TypeScript CLIs as single binaries.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26ae2a8a29031c)
