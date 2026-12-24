---
title: "How to Vibe Code: A Developer's Playbook"
source: "Daily Dose of Data Science (Avi Chawla)"
date: 2026-04-02
topic: llm-usage
tags: [ai-assisted-development, context-engineering, spec-driven-development, subagents, agent-skills, ai-security]
link: "https://blog.dailydoseofds.com/p/how-to-vibe-code-a-developers-playbook"
gmail_thread: "19d4b0463d14e310"
---

## Summary

A playbook for AI-assisted development that separates "pure vibe coding" (accepting output unread, fine for throwaway prototypes) from disciplined AI-assisted engineering where you own every line. It sets out five practices (spec before prompting, context engineering, a plan-execute-verify loop, test-first, security review), three anti-patterns, and then walks through them with Mistral Vibe, an open-source CLI coding agent: exploring an Express.js + SQLite task API, planning and implementing a "delete account" feature, verifying it with a subagent and shipping the PR with a custom skill.

## Key takeaways

- Perception gap: a randomized trial found experienced developers were 19% slower with AI tools while believing they were 20% faster, so measure, don't trust the feeling.
- A good spec has three parts: intent (what and why), constraints (stack, patterns, what not to do) and acceptance criteria (testable "done"); a 15-line markdown file is enough. For bigger features let the AI interview you, write the spec, then execute it in a fresh session.
- Make architectural decisions yourself; otherwise the agent picks demo-friendly defaults that fail in production.
- Context engineering: start a new session per task, load context just in time (paths, grep) instead of dumping the codebase, and keep context files to what the agent cannot infer (conventions, constraints, security rules).
- Feedback must be precise: "auth middleware should read the Authorization header, not X-Token, and return 401 on expired tokens", not "that's wrong".
- Tests first: write or review failing tests, confirm they fail, then let the agent make them pass, so intent is validated before you read the implementation.
- Security: about 45% of AI-generated code introduced vulnerabilities in one study and AI co-authored PRs showed 2.74x the vulnerability rate; put "parameterised queries, no hardcoded secrets, validate inputs" in the context file, have the agent self-review, and verify every suggested package (slopsquatting).
- Anti-patterns: the endless fix-one-bug-make-another loop (stop and read the code), merging code you can't explain, and session drift (restart, carrying only spec and decisions).
- Subagents verify in an isolated context and return a compressed result, keeping the main agent's context clean; repeated workflows (like ship-a-PR) become skills invoked as slash commands.

## Links

- [How to vibe code: A developer's playbook](https://blog.dailydoseofds.com/p/how-to-vibe-code-a-developers-playbook) — The full article with screenshots of the Mistral Vibe demo; summary from the mail. (not read: fetch limit)
- [Mistral Vibe overview](https://docs.mistral.ai/mistral-vibe/overview) — Docs for the open-source CLI agent: agent modes (default approval, read-only plan, accept-edits, auto-approve), `@` file references, subagents, skills in `~/.vibe/skills/` or `.vibe/skills/`, config.toml and programmatic mode with `--max-turns` and `--max-price`; summary from the issue. (not read: fetch limit)

## Packages and tools

- [Mistral Vibe](https://pypi.org/project/mistral-vibe/) — Apache-2.0 CLI coding agent from Mistral, model-agnostic and self-hostable, with plan mode, subagents, skills and cost caps · area: ai-llm
- [Devstral 2](https://docs.mistral.ai/mistral-vibe/overview) — Mistral's coding model behind Vibe; the 24B version runs locally on an RTX 4090 at 4-bit · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Inference server that can host Devstral locally for Vibe · area: ai-llm
- [Ollama](https://github.com/ollama/ollama) — Local model runner, another way to serve Devstral offline · area: ai-llm
- [GitHub CLI](https://github.com/cli/cli) — `gh`, used by the ship-pr skill to open the pull request · area: cli-terminal
- [DeepEval](https://github.com/confident-ai/deepeval) — Open-source LLM evaluation framework (from the sponsor slot; powers Confident AI's trace-to-metric feature) · area: testing

## Worth learning next

- Write a short spec template (intent, constraints, acceptance criteria) for backend features and use it as the first message to a coding agent.
- Add a security section to your repo's agent context file (parameterised queries, secrets handling, input validation) and test whether output changes.
- Subagent patterns for verification in Claude Code or similar tools.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-to-vibe-code-a-developers-playbook
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4b0463d14e310)
