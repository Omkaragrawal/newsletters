---
title: "Congrats to the Google I/O 2026 Writing Challenge Winners! | DEV Digest"
source: "DEV Community"
date: 2026-06-11
topic: llm-usage
tags: [ai-generated-code, prompt-engineering, typescript, career, digest]
link: ""
gmail_thread: "19eb7d210ee3d2a6"
---

## Summary

A DEV Community digest of seven posts, most about working with AI. The lead post announces the Google I/O 2026 writing challenge winners, whose entries covered the AppFunctions API for agents, a new Managed Agents API, migrating off the deprecated Gemini CLI and testing Gemini 3.5 Flash in production. Other posts argue that working LLM output can still hide architectural and security flaws, that "prompting" is really communication plus engineering judgment, and that two LLM jailbreak detectors fail together more than expected. The rest cover a cautionary layoff story about an "AI skill" built from one engineer's experience, twelve career lessons from a decade of coding, and the everyday reality of TypeScript.

## Key takeaways

- Two LLMs used side by side as jailbreak detectors give less redundancy than expected: shared training data and similar safety tuning make them miss the same persuasive and role-play prompts, so an ensemble of similar models is weak defence in depth.
- Code that runs is not proof of good code: LLM output is convincing in general cases but often carries structural and security flaws in specialised domains, so expert review stays essential.
- Capturing an expert's past diagnoses in an AI system covers known failures only; novel production incidents outside the training data still need people, and dropping them can cost more later.
- Career lessons: estimates are guesses, show progress through small tasks, a working prototype beats a long document, coding is not the finish line, and most project failures come from unclear expectations and scope rather than code.
- Automate formatting and style rules, keep tests around legacy code, refactor inside your tasks rather than as unrequested big rewrites, and solve today's problem instead of writing "just in case" code.

## Links

- [Congrats to the Google I/O 2026 Writing Challenge Winners!](https://dev.to/devteam/congrats-to-the-google-io-writing-challenge-winners-1364) — DEV's winner list for its Google I/O challenge; entries covered the AppFunctions API, the Managed Agents API, the Gemini CLI deprecation and migration, Gemini 3.5 Flash in production and the shift to on-device AI. (not read: fetch limit)
- [My company packaged 12 years of my experience into an AI Skill, then laid me off. When it crashed, the CTO called at 5x my salary.](https://dev.to/xulingfeng/my-company-packaged-12-years-of-my-experience-into-an-ai-skill-then-laid-me-off-when-it-crashed-4b3e) — An engineer's account of training an AI system on his diagnostic know-how, being laid off once it scored well, and being rehired at a premium after it failed on novel incidents. (not read: fetch limit)
- [The Code Works. What Could Possibly Go Wrong?](https://dev.to/sylwia-lask/the-code-works-what-could-possibly-go-wrong-5hbm) — Why plausible LLM-written code in specialised areas such as architecture can hide structural and security problems without an expert reviewer. (not read: fetch limit)
- [12 Hard Truths About Coding I Learned the Hard Way After 10+ Years](https://dev.to/canro91/12-hard-truths-about-coding-i-learned-the-hard-way-after-10-years-124j) — Twelve short lessons: estimates are guesses, make progress visible, prototypes over documents, coding is not the end, seniority means more meetings, tests protect legacy apps, avoid unrequested refactors, skip tool debates, automate style, failures come from communication gaps, many bugs are unstated assumptions, and solve today's problem.
- [I Made Two AI Models Fight Each Other. They Agreed Way Too Much.](https://dev.to/ggle_in/i-made-two-ai-models-fight-each-other-they-agreed-way-too-much-4jb5) — An experiment pairing two different LLMs as jailbreak detectors that found their failures highly correlated, giving only a small safety gain. (not read: fetch limit)
- [The 'Prompt' Is Not a Skill — And We Need to Stop Pretending](https://dev.to/harsh2644/the-prompt-is-not-a-skill-and-we-need-to-stop-pretending-3m18) — Argues prompting is just communication; the real skill is the judgment to spot silent errors, weigh trade-offs and verify architecture. (not read: fetch limit)
- [You're a Real TypeScript Developer Only If...](https://dev.to/hadil/youre-a-real-typescript-developer-only-if-1d9o) — A light list of shared TypeScript experiences: migration friction, the pull of `any`, complex generics, strict mode surprises and compiler errors. (not read: fetch limit)

## Packages and tools

- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal agent for Gemini; challenge entries covered its deprecation and migration steps · area: ai-llm
- [TypeScript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript discussed in the strict-mode and generics post · area: build-tooling

## Worth learning next

- Layered LLM guardrails that don't rely on similar models agreeing (classifiers, rules, output checks)
- Review checklists for AI-written backend code: security, error handling and architecture fit

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19eb7d210ee3d2a6)
