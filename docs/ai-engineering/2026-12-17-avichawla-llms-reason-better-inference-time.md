---
title: "How Production LLMs Reason Better At Inference Time"
source: "Daily Dose of Data Science"
date: 2026-12-17
topic: ai-engineering
tags: [test-time-compute, reasoning, agents, coding-agents, reinforcement-learning]
link: "https://blog.dailydoseofds.com/p/how-production-llms-reason-better-729"
gmail_thread: "1a28128330fb5c81"
---

## Summary

Two parts. First, how a multi-agent "Claude Code factory" fixed its weak spot: git worktrees isolated code, but the shared Markdown ledger of tickets and run records allowed double claims and stuck tickets, so it moved into a branchable graph database with leases. Second, eight inference-time reasoning techniques (chain of thought, majority voting, best-of-N, extended thinking, self-refinement, tree of thought, beam search with a process reward model, MCTS) grouped as parallel or sequential scaling, with where each fails.

## Key takeaways

- When several agents share a work queue, claim tickets with a conditional write (set owner only if still open) plus a lease, so racing runs can't take the same ticket and a crashed run's ticket can be reclaimed when the lease expires; also record which agent changed what.
- Inference-time compute is charged per request forever, while training is paid once; but at matched FLOPs, test-time compute has beaten a 14x larger model on problems the small model could already sometimes solve.
- Majority voting fixes random errors, not systematic ones: if the model misreads a problem the same way every time, the vote returns the wrong answer with more confidence.
- Best-of-N against a reward model over-optimizes: true quality rises, peaks and then falls as N grows, because the search starts finding what the scorer likes.
- More thinking isn't always better (accuracy can drop as traces lengthen on distractor-laden tasks), and self-refinement can be net negative: in one test it fixed 7.6% of wrong answers but broke 8.8% of right ones.
- Beam search with a process reward model beats best-of-N at small budgets but not large ones; DeepSeek dropped MCTS and process reward models for R1 and put the search into the weights with rule-based rewards instead.

## Links

- [Omnigraph](https://github.com/ModernRelay/omnigraph) — Open-source graph database with git-style branches and a typed schema, used to hold tickets, specs and run records per ticket branch. (not read: from issue text)

### RL course series

- [Part 1: foundations, agent-environment loop, reward hypothesis](https://www.dailydoseofds.com/rl-course-part-1/) — (not read: from issue text)
- [Part 2: MDPs and value functions](https://www.dailydoseofds.com/rl-course-part-2/) — (not read: from issue text)
- [Part 3: Bellman equations and dynamic programming](https://www.dailydoseofds.com/rl-course-part-3/) — (not read: from issue text)
- [Part 4: Q-learning and SARSA](https://www.dailydoseofds.com/rl-course-part-4/) — (not read: from issue text)
- [Part 5: function approximation](https://www.dailydoseofds.com/rl-course-part-5/) — (not read: from issue text)
- [Part 6: deep RL and DQN](https://www.dailydoseofds.com/rl-course-part-6/) — (not read: from issue text)
- [Part 7: policy gradients and actor-critic](https://www.dailydoseofds.com/rl-course-part-7/) — (not read: from issue text)
- [Part 8: PPO for LLM post-training](https://www.dailydoseofds.com/rl-course-part-8/) — (not read: from issue text)
- [Part 9: RLHF and reward model training](https://www.dailydoseofds.com/rl-course-part-9/) — (not read: from issue text)
- [Part 10: verifiable rewards and GRPO](https://www.dailydoseofds.com/rl-course-part-10/) — (not read: from issue text)
- [Part 11: the reward signal problem for agents](https://www.dailydoseofds.com/rl-course-part-11) — (not read: from issue text)
- [Part 12: environments, trajectories and the training loop](https://www.dailydoseofds.com/rl-course-part-12) — (not read: from issue text)
- [Part 13: RL in production at AI teams](https://www.dailydoseofds.com/rl-course-part-13) — (not read: from issue text)

## Packages and tools

- [Omnigraph](https://github.com/ModernRelay/omnigraph) — Graph database with git-style branches, typed schema and per-commit authorship. · area: databases-orms
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent run in parallel, one git worktree per ticket, in the factory setup. · area: ai-llm

## Worth learning next

- Lease-based work claiming (conditional update plus expiry) for a job queue in Postgres or Redis, as used by agent factories and ordinary workers alike.
- Self-consistency (majority voting) vs best-of-N with a judge on a small internal eval, measuring accuracy against cost per request.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/how-production-llms-reason-better-729
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28128330fb5c81)
