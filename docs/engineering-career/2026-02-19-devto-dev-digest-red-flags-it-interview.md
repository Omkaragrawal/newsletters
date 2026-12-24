---
title: "If You See These Red Flags in an IT Interview - Run (Real Stories) | DEV Digest"
source: "DEV Community Digest"
date: 2026-02-19
topic: engineering-career
tags: [dev-digest, interviewing, career-growth, multi-agent]
link: ""
gmail_thread: "19c76d8f72114e57"
---

## Summary

A DEV Community digest led by a post collecting real stories of warning signs in tech interviews: year-long hiring processes, forms that quietly test how much overtime you will tolerate, disrespectful questions, companies that get defensive when you point out a flaw, and coding tests that assume you will cheat. Other picks argue that deleting code is the key skill in an era of AI-inflated codebases, that web development spans far more than frontend and backend, a deployment bug caused by unpinned dependencies, a 3D avatar side project, and a new DEV education track on building multi-agent systems with Google's ADK.

## Key takeaways

- Treat the interview as a preview of the job: how a company runs hiring (speed, respect, how it reacts to criticism) is how it will treat you, so a probing "how much do you value work-life balance" question predicted 10 to 12 hour days.
- A company that brushes off a security weakness you raise in the interview is showing you its engineering culture; ask a pointed technical question on purpose and watch the reaction.
- Pin dependency versions (lockfiles, exact versions) so the cloud build installs what ran locally; an unpinned AI SDK broke a deploy with 500 errors.
- With AI tools generating code cheaply, removing code and keeping systems small becomes a more valuable skill than producing more.

## Links

- [If You See These Red Flags in an IT Interview - Run (Real Stories)](https://dev.to/sylwia-lask/if-you-see-these-red-flags-in-an-it-interview-run-real-stories-4am7) — Real cases: a year-long process ending in a lowball offer, a startup form that probed overtime tolerance before 10 to 12 hour days, a sexist remark from a recruiter, a company calling its own security gap "sufficient", fully recorded and screen-shared coding tests that ban documentation, plus reader stories of ghosting after on-site tests and a CTO arriving late from a video game.
- [Web Development Is More Than Frontend and Backend (Here's What Actually Matters)](https://dev.to/hadil/web-development-is-more-than-frontend-and-backend-heres-what-actually-matters-23kc) — Argues that real web work also covers areas outside the frontend/backend split. (not read: fetch limit)
- [The most valuable skill in 2026 isn't writing code. It is deleting it.](https://dev.to/the_nortern_dev/the-most-valuable-skill-in-2026-isnt-writing-code-it-is-deleting-it-53j1) — Says AI tools are causing an inflation of software and that pruning code is now the scarce skill. (not read: fetch limit)
- [Suffering from BUGS: How I Almost Deleted My Entire Project](https://dev.to/maame-codes/suffering-from-bugs-how-i-almost-deleted-my-entire-project-1eef) — An app that worked locally failed on Render because unpinned dependencies pulled an outdated AI library; the fix was locking versions, and the author also swapped a slow Gemini model for Groq to meet speed needs.
- [How a DEV Friend and I Brought Two Avatars to Life](https://dev.to/itsugo/how-a-dev-friend-and-i-brought-two-avatars-to-life-chp) — A collaboration that built a web scene where two 3D avatars made in VRoid Studio hold an animated conversation driven by structured dialogue data, using VRMA animations and JavaScript.
- [Introducing Our Next DEV Education Track: "Build Multi-Agent Systems with ADK"](https://dev.to/devteam/introducing-our-next-dev-education-track-build-multi-agent-systems-with-adk-4bg8) — A track made with Google AI where intermediate developers follow a codelab, then build a multi-agent web app with Google's Agent Development Kit and the A2A protocol, each agent deployed as its own Cloud Run service.

## Packages and tools

- [Agent Development Kit (ADK)](https://github.com/google/adk-python) — Google's framework for building and orchestrating multi-agent systems. · area: ai-llm
- [Cloud Run](https://cloud.google.com/run) — Google Cloud's serverless container platform, used to deploy each agent as a separate service. · area: devops-infra
- [VRoid Studio](https://vroid.com/en/studio) — Free tool for creating 3D anime-style avatars in the VRM format. · area: frontend-ui
- [Render](https://render.com/) — Cloud platform for deploying web apps and services. · area: devops-infra
- [Groq](https://groq.com/) — Fast LLM inference service the bug post switched to. · area: ai-llm

## Worth learning next

- Reproducible builds in Node.js: `npm ci`, lockfiles, exact versions and Renovate-style update flows.
- Agent-to-agent (A2A) protocol basics and how to split agents into separately deployed services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c76d8f72114e57)
