---
title: "Karpathy's 3 Rules for Coding with AI"
source: "The Coding Gopher"
date: 2026-12-28
topic: llm-usage
tags: [coding-agents, autoresearch, verification, agent-loop, agents-md]
link: "https://thecodinggopher.substack.com/p/karpathy-3-rules-coding-with-ai"
gmail_thread: "1a2b94e853748c79"
---

## Summary

Three rules for working with coding agents drawn from Andrej Karpathy's talks and his autoresearch project: set the autonomy level by how you'll catch mistakes, make the agent prove its work against a locked check, and keep ownership of the rules that have no number. The authors ran Karpathy's overnight three-file loop on their own near-duplicate finder and show how a roughly 16x faster but subtly wrong version would have been merged without a locked correctness check.

## Key takeaways

- Move the autonomy slider only as far as your check reaches: a line you can see, a function you can diff, a feature needs tests, and an overnight run needs an automatic check that works while you sleep.
- The autoresearch loop is three files: a locked scorer the agent may not edit (prepare.py / check.py), one file the agent may edit, and a plain-English program.md with the goal and the keep/reset rule. A fixed time budget per try keeps runs comparable; a locked exam stops the agent "improving" by making the test easier.
- Their run: 3,000 product titles, 9.1 s brute force, 8 tries, 4 kept, final 0.26 s (35x) with all 1,122 pairs found. Try 5 ran in 0.55 s but found only 1,104 pairs because of a one-step rounding error in a rare-word filter; it read fine in the diff.
- Build the check from the slow, obvious version you trust: save its output as ground truth, then let the agent optimise against both correctness and speed.
- Noisy measurements cause confident wrong decisions: a busy machine made a two-process version look "no faster" when it was nearly 2x faster. Run each measurement three times, use the median, and keep the machine quiet.
- Give the agent a short CLAUDE.md or AGENTS.md with four things only: how to run the project, how to prove a change works, what must never be touched, and mistakes it already made.
- Rule 3: some bugs have no metric. Karpathy's MenuGen agent linked sign-in and payments by email address, but a payment belongs to a user id; decisions like identity, duplicate requests and what may never be deleted stay with you, written into the agent's note.

## Links

- Andrej Karpathy at YC AI Startup School (June 2025) — The talk that introduced the autonomy slider for AI tools, from autocomplete to whole-project changes. (not read: from issue text; redirect-only link)
- Andrej Karpathy at Sequoia AI Ascent 2026 — Talk with the line that ordinary software automates what you can specify while LLMs automate what you can verify, plus the MenuGen email-versus-user-id story. (not read: from issue text; redirect-only link)
- [karpathy/autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's project where an agent edits a small language model's training code overnight, five minutes per try, keeping a commit only if val_bpb improves (about 12 tries an hour). (not read: from issue text)

## Packages and tools

- [autoresearch](https://github.com/karpathy/autoresearch) — Karpathy's three-file overnight agent loop for improving training code against a locked metric · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Coding agent that reads CLAUDE.md at session start · area: ai-llm

## Worth learning next

- Apply the locked-check loop to a Node.js hot path: write a benchmark plus golden-output test with node:test, then let an agent optimise one file.
- Benchmark hygiene (warm-up, medians, isolated machines) for Node.js performance work.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/karpathy-3-rules-coding-with-ai
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2b94e853748c79)
