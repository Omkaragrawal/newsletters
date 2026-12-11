---
title: "My Playbook to Turn One Repetitive Task Into Your First AI Agent (Steal These 4 Prompts)"
source: "AI Action Letter (Abhijay Vuyyuru)"
date: 2026-12-03
topic: llm-usage
tags: [agents, prompting, agent-skills, definition-of-done, workflows]
link: "https://abhijayvuyyuru.substack.com/p/my-playbook-to-turn-one-repetitive"
---

## Summary

A practical "delegation loop" for turning a repeated task into a reusable agent skill: have the model interview you to write a playbook (SKILL.md), save reusable templates into a files folder with an index, and add a verifiable definition of done the agent must check and report against. A weekly sales recap is used as the worked example, including a deliberately broken run. The sponsored second half maps the same structure onto Microsoft Copilot Studio.

## Key takeaways

- Prompt the model to interview you one question at a time (at least eight questions) about triggers, inputs, steps, decision rules, done checks, past edge cases and what bad output looks like before it writes anything.
- Playbook sections: purpose, when to use, inputs, numbered steps, explicit "if X then Y" decisions, definition of done, edge cases.
- Save reusable approved artefacts (templates with placeholders plus one filled example) and keep an INDEX.md; never store secrets or unapproved drafts.
- Definition of done = 5-10 checks with observable evidence (numbers traced to source rows, counts, links). The agent reports Pass/Fail/Unverified per check and stops for review if more than two fail.
- Test both a clean case and a case that should halt (e.g. a missing region must be flagged, not treated as zero); when the agent gets it wrong, fix the rule in the playbook and rerun both.
- Production wiring ideas: event triggers on new inputs, tools limited to creating review drafts, approval before sending, and an idempotency key (e.g. reporting week) so retries do not create duplicates.

## Worth learning next

- Writing Agent Skills (SKILL.md) for your own repeated engineering tasks, such as release notes or incident summaries.
- Designing verifiable acceptance checks for agent output in CI.
