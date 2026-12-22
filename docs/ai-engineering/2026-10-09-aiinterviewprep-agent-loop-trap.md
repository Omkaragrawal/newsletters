---
title: "AI Agent Engineering Interview #20 - The Agent Loop Trap"
source: "AI Interview Prep"
date: 2026-10-09
topic: ai-engineering
tags: [coding-agents, agent-evals, swe-bench, interview-prep]
link: "https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-20"
gmail_thread: "1a11fd4a4e035af1"
---

## Summary

An interview scenario: a fixed localize-then-patch pipeline with no tool loop beats your full coding agent on SWE-bench. The answer is that this measures model-harness fit and training, not the ceiling of agent loops, as the Agentless episode showed before models were post-trained on agent trajectories.

## Key takeaways

- Agentless-style pipelines (predict files, narrow to classes/functions, pick lines, generate one patch) beat many agents while models were trained mostly on one-shot code fixes and barely on tool loops.
- A loop needs extra skills: valid tool calls in an edit format the model knows, using test feedback instead of retrying the same fix, knowing when to stop, and not drowning in huge grep output. Each step is another chance to fail.
- Diagnose first: read trajectories and bucket failures (wrong file, malformed edit, ignored test output, quit early).
- Check model-harness fit: an unfamiliar edit format alone can sink a strong model.
- Fix with agentic post-training (RL on executable repo environments across several harnesses), not by deleting the loop; keep the simple pipeline as a floor that the agent must beat to justify its latency and token cost.

## Links

- [AI Agent Engineering Interview #20](https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-20) — The post itself; it names the Agentless approach but has no outbound links.

## Worth learning next

- Trajectory analysis and failure taxonomies for coding agents.
- Using a cheap deterministic pipeline as a baseline before adding an agent loop to a backend workflow.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/ai-agent-engineering-interview-20
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11fd4a4e035af1)
