---
title: "How to Do Spec-Driven Development"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-07-27
topic: llm-usage
tags: [spec-driven-development, coding-agents, ai-workflow, test-planning, prompting]
link: "https://newsletter.eng-leadership.com/p/how-to-do-spec-driven-development"
gmail_thread: "19fa405384aabca2"
---

## Summary

Gregor describes how Larridin, an AI-native startup, does spec-driven development, based on talks with its CTO Ameya Kanitkar and engineers. The workflow runs in six steps: spike the risky parts, promote the spike to a commented reference implementation, write a tight spec, write the test plan before the implementation plan, have an LLM produce a detailed file-by-file implementation plan, and let a small model implement it. Every engineer owns a feature end to end, from spec to verification. The post ends with when the approach is worth the overhead and when a plain prompt-and-review loop is better.

## Key takeaways

- Spike unknowns before writing the spec: throwaway code that answers "does this actually work?" (edge cases, hot-path latency, large result sets), stopping as soon as there is an answer, so open options don't leak into the spec.
- Keep the working spike as a reference implementation in a known repo path (for example `spec/spikes/reference/<name>`), with comments marking which parts prove the approach and which are shortcuts; an uncommented spike can be copied wrong parts and all.
- Spec structure: problem statement, non-goals, assumptions (decide things like cursor vs offset pagination so the model doesn't pick silently), link to the reference, architecture (data model, module boundaries, interfaces, error handling), and test plan. Write the smallest spec that is unambiguous; "obvious to you" isn't obvious to the model.
- Make tests measurable: not "handles large inputs gracefully" but "processes 10k rows in under 2 seconds with under 500MB memory"; not "fails safely" but "returns 400 with a specific error code when customer_id is missing". The named test list is the definition of done.
- The implementation plan is far more detailed than the spec (roughly 3k lines for an 800-line spec), kept in a `plans` folder; if it makes a new architecture decision, fix the spec rather than patching the plan.
- Use a stronger model to write the spec and a cheaper one to implement it; with a clear plan even a small model like Haiku works, which matters as token costs rise.
- Skip it for small changes such as a single-file refactor, where prompting and reviewing the code is faster.

## Links

- The links to Larridin (the profiled company, which builds a platform for measuring AI adoption and fluency), its CTO, the example spec, example implementation plan, the explainer on spike tasks and Gregor's earlier article on Michael Bolin's Codex workflow are only linked through tracking redirects in the email. (not read: failed)

## Packages and tools

- [Notion](https://www.notion.so/) — Mentioned as where the Codex tech lead drafts specs for teammates to comment on. · area: utilities
- [Claude Haiku](https://www.anthropic.com/claude/haiku) — Small model cited as good enough to implement from a detailed plan. · area: ai-llm

## Worth learning next

- Writing a spec template (problem, non-goals, assumptions, reference, architecture, test plan) for Node.js backend features and trying it with Claude Code.
- Turning test-plan bullets into failing tests first (TDD with agents).

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-to-do-spec-driven-development
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa405384aabca2)
