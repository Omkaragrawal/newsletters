---
title: "A very literal \"debugging\" issue, building a container from scratch, a closer look at `npm run dev`, and more!"
source: "DEV Community"
date: 2026-05-27
topic: docker-containers
tags: [containers, linux, npm, ai-agents, community-digest]
link: ""
gmail_thread: "19e6890e3f8ffe63"
---

## Summary

DEV Community's weekly newsletter with the editors' top seven posts of the previous week. Highlights for a backend reader: building a container in about 60 lines of Go using Linux primitives, what really happens when you run `npm run dev`, and a catalogue of 20+ AI agent failure modes beyond hallucination. Also: a home-network analysis tool born from a literal bug, AI and junior developer careers, tool calling shown with turtle graphics and Gemma, and accessibility as developer advocacy.

## Key takeaways

- A container is not a special object: it is a normal process wrapped in Linux namespaces and cgroups, which is why you can build one from scratch in a few dozen lines of Go.
- `npm run dev` goes through shell lookup of the script, npm adding `node_modules/.bin` to PATH, the dev server starting and finally the framework's hot reload (React Fast Refresh).
- Agent failures go well beyond hallucination; the linked post lists more than 20 practical failure modes from engineering posts, talks and the author's own work.
- On AI and juniors: the argument is that org-chart decisions, not AI itself, are what remove junior roles.

## Links

### Top 7 posts of the week

- [Real-life debugging story + home network analysis: Peekyport](https://dev.to/annavi11arrea1/real-life-debugging-story-home-network-analysis-peekyport-a10) — A developer builds a free, local tool for analysing their home network after a very literal "debugging" situation (not read: fetch limit).
- [What happens when you run `npm run dev`](https://dev.to/lovestaco/what-happens-when-you-run-npm-run-dev-ae9) — Walks through the command from shell lookup to React Fast Refresh (not read: fetch limit).
- [Shipping your machine: building a container in 60 lines of code (part 1)](https://dev.to/yechielk/shipping-your-machine-building-a-container-in-60-lines-of-code-part-1-14ma) — Builds a container from scratch in Go with native Linux features to show what containers really are (not read: fetch limit).
- [AI isn't replacing junior devs. Your org chart is.](https://dev.to/aws/ai-isnt-replacing-junior-devs-your-org-chart-is-1edp) — Reconciles two opposing views of AI's effect on junior developers and what it means for engineering leaders' decisions (not read: fetch limit).
- [AI agent failure modes beyond hallucination](https://dev.to/maximsaplin/ai-agent-failure-modes-beyond-hallucination-208g) — A catalogue of more than 20 practical agent failure modes gathered from posts, talks and experience (not read: fetch limit).
- [Demystifying AI agents with Turtle & Gemma](https://dev.to/googleai/demystifying-ai-agents-with-turtle-gemma-4ajj) — Shows how tool calling works by having Gemma turn voice prompts into turtle-graphics calls live (not read: fetch limit).
- [Accessibility: this looks like a job for a developer advocate!](https://dev.to/andyhaskell/accessibility-this-looks-like-a-job-for-a-developer-advocate-2a12) — On the overlap between accessibility engineering and developer relations skills (not read: fetch limit).
- [Top 7 featured DEV posts of the week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-45na) — The full roundup post (not read: fetch limit).

## Packages and tools

- [Gemma](https://ai.google.dev/gemma) — Google's open-weight model family, used in the turtle-graphics tool-calling demo · area: ai-llm

## Worth learning next

- Linux namespaces and cgroups v2 from first principles, then compare with what Docker adds on top.
- Turn the agent failure-mode list into checks for an agent you run in production.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6890e3f8ffe63)
