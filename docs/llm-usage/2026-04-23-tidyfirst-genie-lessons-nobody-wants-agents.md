---
title: "Genie Lessons: Nobody Wants Agents"
source: "Software Design: Tidy First?"
date: 2026-04-23
topic: llm-usage
tags: [multi-agent, coding-agents, ai-assisted-coding, developer-productivity]
link: "https://tidyfirst.substack.com/p/genie-lessons-nobody-wants-agents"
gmail_thread: "19dbae081b3c95c1"
---

## Summary

Kent Beck's weekly "Genie Lesson" from a live session using Intent by Augment Code, a multi-agent tool with a coordinator, an implementer and a verifier, on an adaptive radix tree in Go tuned for readability. The swarm sort of worked, but he found himself managing it: tracking which agent did what and holding state the tool should have held. His conclusion is that multi-agent is a feature, while what developers want is outcome orientation: describe the result and have the tool say whether it is achievable and at what cost. He also points to the unsolved frontier of multiplayer, where several humans steer development together.

## Key takeaways

- Judge agent tools by whether they deliver outcomes ("how much faster can this get, how hard, how costly?"), not by how many agents they run; multi-agent orchestration is a means, not the goal.
- A swarm that makes you track agents and decide when to interrupt has moved state into your head; that is a sign the tool is offloading coordination onto you.
- Beck has never kept two agents on the same codebase at once without losing the thread, which is a caution against parallel agents on shared code without strong isolation.
- The inversion worth noticing: five agents can work on one codebase simultaneously, but five people cannot; real-time collaborative, human-steered augmented development is the open problem.
- His "Freudian" framing of coordinator, implementer and verifier (superego, id, ego) is a handy way to think about role separation in agent harnesses.

## Packages and tools

- [Intent (Augment Code)](https://www.augmentcode.com/) — Multi-agent coding tool with coordinator, implementer and verifier roles; the tool used in this session (the issue was sponsored by it) · area: ai-llm

## Worth learning next

- Practise outcome-style prompts: ask an agent for feasibility, effort and cost estimates before asking it to implement.
- Git worktrees or separate branches as isolation when running more than one coding agent.

## Source

- Issue on the web: https://tidyfirst.substack.com/p/genie-lessons-nobody-wants-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dbae081b3c95c1)
