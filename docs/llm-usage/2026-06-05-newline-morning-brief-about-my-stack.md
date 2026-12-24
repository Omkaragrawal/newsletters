---
title: "My morning brief is about my stack, not my feed"
source: "newline (fullstack.io)"
date: 2026-06-05
topic: llm-usage
tags: [agents, scheduled-agents, claude-code, dependency-management, prompting]
link: ""
gmail_thread: "19e98c9ebc04cd82"
---

## Summary

A short piece from the newline team on replacing daily Hacker News reading with a scheduled agent that watches only the stack you run. The agent uses the model's built-in web fetch and web search (no MCP needed for the basic version) to check release pages and changelogs for your dependencies, look for security advisories from the last 24 hours, and catch provider news like new models, pricing changes or deprecations, then emails a five-bullet brief every weekday morning. The mail closes with a promotion for the team's paid in-person event, which is not covered here.

## Key takeaways

- A "watch X for me" agent is just three parts: a schedule fires a prompt, the prompt can reach the web, and the result lands where you will see it (email); Claude Code's `/schedule` or Cowork's Scheduled tab can run it.
- Constrain the output hard: five bullets (most important item, two dependency releases with version and the one line that matters, one security item, one thing worth reading), each under 25 words, with "nothing today" instead of padding.
- Expect to tune it for a few mornings; early briefs pad or watch the wrong things, and you fix that in the prompt.
- The limit of the basic version: it cannot tell which release matters to how your code uses a library, such as a minor bump that silently changes a default you rely on; that needs the agent calibrated to your actual usage (for example, by giving it your lockfile and key call sites).

## Links

- The only link in the mail is to the team's paid event page, which is promotion. (not read: failed)

## Worth learning next

- Feeding an agent your `package-lock.json` and `npm audit` output so the brief flags only advisories and default changes that touch your Node.js services.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e98c9ebc04cd82)
