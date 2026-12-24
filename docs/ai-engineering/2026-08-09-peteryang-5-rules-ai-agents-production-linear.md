---
title: "5 Rules for Building AI Agents That Work in Production | Nan Yu & Jacob Shumway"
source: "Peter Yang (Behind the Craft)"
date: 2026-08-09
topic: ai-engineering
tags: [ai-agents, agent-design, context-engineering, agent-evals, podcast]
link: "https://creatoreconomy.so/p/5-rules-for-building-ai-agents-in-production-linear-nan-jacob"
gmail_thread: "19fe6e08a2d2fccc"
---

## Summary

A podcast episode with Nan Yu and Jacob Shumway, who built Linear Agent at Linear. They walk through building a production agent from the first internal memo to launch: mapping the real workflow, a demo going from a Slack thread to code in six minutes, prototyping with the biggest model, giving the agent tools to fetch context instead of stuffing the prompt, and using evals to make it reliable. The email has the chapter list and the first two of ten takeaways; the rest is cut off.

## Key takeaways

- Before building, map the actual workflow: where work starts, which systems hold context, which actions finish the job, what "done" means, and where a human must review.
- Meet users where work already starts: if requests begin in Slack, make Slack the agent's on-ramp instead of a separate chatbot.
- Give the agent tools to load context, not context itself: start with minimal instructions and let it pull only the data and instructions the current task needs.
- When prototyping, use the biggest model until it works, then optimise cost later.
- Use evals on output quality to make the agent reliable as models change.
- Partial note: only the first two of ten written takeaways were in the email.

## Links

- [Introducing Linear Agent (Linear changelog)](https://linear.app/changelog/2026-03-24-introducing-linear-agent) — Linear's launch of the agent discussed in the episode. (not read: fetch limit)
- [How we use Linear Agent at Linear](https://linear.app/blog/how-we-use-linear-agent-at-linear) — Linear's own write-up of how the team uses the agent internally. (not read: fetch limit)
- [Episode on YouTube](https://creatoreconomy.so/p/5-rules-for-building-ai-agents-in-production-linear-nan-jacob) — The full episode with demos is embedded in the web post. (not read: fetch limit)

## Packages and tools

- [Linear Agent](https://linear.app/docs/linear-agent) — Linear's built-in AI agent that takes work from Slack and issues through to code · area: ai-llm

## Worth learning next

- Designing agent tools (search, fetch, list) with clear descriptions so the model can pull context on demand.
- Writing a small eval set from real tickets before shipping an internal agent.

## Source

- Issue on the web: https://creatoreconomy.so/p/5-rules-for-building-ai-agents-in-production-linear-nan-jacob
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fe6e08a2d2fccc)
