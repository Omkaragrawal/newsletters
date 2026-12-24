---
title: "Coding still matters. But it's no longer what separates skilled developers."
source: "GitHub (Branching Out, LinkedIn)"
date: 2026-03-10
topic: engineering-career
tags: [career-growth, ai-coding-agents, delegation, github-actions, cli-tools]
link: "https://www.linkedin.com/pulse/coding-still-matters-its-longer-what-separates-skilled-developers-znhac"
gmail_thread: "19cd96a22ccf97ac"
---

## Summary

GitHub's LinkedIn newsletter argues that with syntax cheap and context expensive, the differentiating skill is orchestration: moving work across repositories, tools, teammates and AI agents while keeping context intact. It gives three skills to build, mostly from the terminal with Copilot CLI and the GitHub CLI: delegate the investigation of chores like flaky CI or log digging to an agent, turn any fix you have done twice into a rerunnable workflow, and keep operating and tightening those workflows as repos change. The command examples were images and did not come through in the email.

## Key takeaways

- "If you're fixing it twice, it should be a workflow": capture repeated fixes as a rerunnable automation the whole team can use instead of relying on memory or notes.
- Delegate the reasoning step first (ask an agent why CI failed and what the logs say), then spend your own time deciding what to do.
- Building automation is the easy part; running it is the job. Check workflow health regularly, look for failure patterns and tighten them, because repos and edge cases drift.
- Orchestration skills (delegating, preserving context across systems, designing low-friction workflows) are rarely taught but are becoming a career differentiator.

## Links

- [From coder to orchestrator: how agents shift the role of a developer](https://github.blog/developer-skills/career-growth/from-coder-to-orchestrator-how-agents-shift-the-role-of-a-developer/) — A related GitHub blog post on the same orchestrator theme, found by search; not linked from the email. (not read: fetch limit)

## Packages and tools

- [GitHub Copilot CLI](https://github.com/github/copilot-cli) — Terminal coding agent used to investigate failures and logs. · area: ai-llm
- [GitHub CLI](https://github.com/cli/cli) — `gh`, the command line for GitHub; with a workflow extension it runs and monitors agentic workflows. · area: cli-terminal

## Worth learning next

- Turn one recurring CI or ops fix in your Node.js repo into a GitHub Actions workflow, and add a scheduled health check for it.

## Source

- Issue on the web: https://www.linkedin.com/pulse/coding-still-matters-its-longer-what-separates-skilled-developers-znhac
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cd96a22ccf97ac)
