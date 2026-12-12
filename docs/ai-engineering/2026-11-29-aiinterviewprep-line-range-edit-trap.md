---
title: "AI Agent Engineering Interview #56 - The Line-Range Edit Trap"
source: "AI Interview Prep"
date: 2026-11-29
topic: ai-engineering
tags: [coding-agents, agent-harness, tool-design, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-56"
gmail_thread: "1a2278cc3980aab7"
---

## Summary

An interview-style question: a coding agent's syntax errors spike after replacing sed/echo edits with a cleaner `edit(file, start_line, end_line, new_text)` tool. The answer is that the tool narrowed what the model can see, so boundary mistakes and stale line numbers go unnoticed; the fix belongs in the agent-computer interface (ACI), not in a bigger model.

## Key takeaways

- Line-range edits give the model a keyhole view: it writes lines 40-45 without seeing the closing brace already on line 46, and duplicates it.
- Generation is append-only, so the model cannot glance ahead and un-type a bracket.
- Line numbers go stale after earlier inserts, so later edits land mid-function.
- Errors compound silently until tests fail many steps later, far from the cause.
- Minimal fix: a lint-gated edit (apply to a temp copy, run a syntax check, reject on failure and return the error plus surrounding lines with fresh numbers, otherwise commit and show the new window). SWE-agent ablations found edit plus automatic linting beat the edit tool alone.
- Anchor edits on unique content (str_replace style) instead of line numbers to remove line drift.

## Links

### Related papers (from the author's comment on the post)

- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Introduces SWE-agent, which gives a language model a purpose-built interface for browsing repos, editing files and running tests. It reached state-of-the-art scores on SWE-bench (12.5% pass@1) and HumanEvalFix (87.7%) and shows that the design of the interface itself changes how well the agent performs.
- [Look Before You Leap: Pre-Action Verification for LLM Agents](https://arxiv.org/abs/2609.11957) — Proposes checking an agent's shell commands and code edits with cheap deterministic verifiers before they execute, with the option to abstain when unsure. A static verifier caught 95.8% of invalid commands at a 10% false-positive rate, line-number edits corrupted 99.1% of files after a one-line shift, and an anchor-and-verify applier misapplied only 0.01% of edits.
- [From Completion to Editing: Unlocking Context-Aware Code Infilling via Search-and-Replace Instruction Tuning](https://arxiv.org/abs/2601.13384) — Presents Search-and-Replace Infilling (SRI), which folds an agent's inspect-then-edit loop into a single generation step, plus the SRI-200K dataset and SRI-Coder models. With about 20k training examples, chat models tuned this way beat their base versions at code completion while keeping latency close to fill-in-the-middle.
- [Diff-XYZ: A Benchmark for Evaluating Diff Understanding](https://arxiv.org/abs/2510.12487) — A benchmark that tests whether models can apply a diff, reverse one, or produce one from old and new code. The best edit format depends on the task and model size, with search-replace working best for larger models and small open models gaining little from any format.

## Packages and tools

- [SWE-agent](https://github.com/SWE-agent/SWE-agent) — Research coding agent whose agent-computer interface (with an edit command plus automatic linting) is the article's reference design · area: ai-llm
- [GNU sed](https://www.gnu.org/software/sed/) — Stream editor the agent originally used, together with echo, to edit files from the shell · area: cli-terminal
- [GNU coreutils](https://www.gnu.org/software/coreutils/) — Provides cat and echo, the shell commands the agent used to read and write files before the dedicated edit tool · area: cli-terminal

## Worth learning next

- Designing tool interfaces for your own agents: feedback at the step of the mistake, small focused views, content-anchored operations.
- How coding agents you use (Claude Code, Cursor, etc.) implement edits and linting, to write better project rules and hooks.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-56
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2278cc3980aab7)
