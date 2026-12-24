---
title: "Building Pi, and what makes self-modifying software so fascinating"
source: "The Pragmatic Engineer"
date: 2026-04-29
topic: llm-usage
tags: [coding-agents, agent-harness, automation-bias, code-quality, podcast]
link: "https://newsletter.pragmaticengineer.com/p/building-pi-and-what-makes-self-modifying"
gmail_thread: "19dd9ac52676271d"
---

## Summary

Podcast episode with Mario Zechner, creator of Pi (the minimalist, self-modifying coding agent that OpenClaw is built on), and Armin Ronacher, creator of Flask. They explain why Pi exists, how Armin uses it, and why both remain sceptical of over-automation despite building AI tools. Gergely's nine takeaways cover harness stability, specialised harnesses, automation bias, falling code quality across 30+ teams, the loss of seniors' power to say no, why agents don't refactor, and the value of deliberate friction.

## Key takeaways

- Mario built Pi because Claude Code's behaviour kept shifting as features were added; a harness with as few features as possible behaves more predictably.
- Different tasks need different harnesses; Pi can modify itself so users build a bespoke harness per job, a preview of self-modifying software.
- Automation bias is a top risk: once an agent produces acceptable code a few times, people stop reviewing closely, yet output quality is never guaranteed.
- Across 30+ teams, Armin sees code quality down everywhere ("vibe slop") from review fatigue, automation bias and not knowing how to keep agent output clean.
- Agents feel no maintenance pain, so they rarely refactor and keep extending bad structures, which is why they pile up tech debt; juniors learn from that pain, agents don't.
- Juniors and PMs now generate agent-written counterarguments when seniors reject complexity, making "no" exhausting and letting bad ideas ship.
- Keep useful friction on critical paths: multi-reviewer approval, SLO-based gates and migration checklists make people stop and think.

## Links

- [Python, Go, Rust, TypeScript and AI with Armin Ronacher](https://newsletter.pragmaticengineer.com/p/python-go-rust-typescript-and-ai) — Earlier podcast episode with Armin on languages and AI. (not read: fetch limit)
- [Pi](https://pi.dev) — Home of the minimalist, self-modifying coding agent. (not read: fetch limit)
- [OpenClaw](https://openclaw.ai) — The personal agent built on top of Pi. (not read: fetch limit)
- [Flask](https://flask.palletsprojects.com/en/stable) — Armin's Python web framework. (not read: fetch limit)
- [The creator of Clawd: "I ship code that I don't read"](https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code) — Earlier deep dive with Peter Steinberger on his agent-heavy workflow. (not read: fetch limit)
- [The Final Bottleneck](https://lucumr.pocoo.org/2026/2/13/the-final-bottleneck) — Armin argues AI sped up writing code but review capacity and human accountability are now the hard limit (OpenClaw had 2,500+ open PRs); removing one constraint pushes pressure downstream, and machines cannot carry responsibility.
- [Children's learning with tablet technology is often too passive](https://news.utexas.edu/2017/08/22/childrens-learning-with-tablet-technology-is-often-passive) — University of Texas research on passive versus active learning with tablets, cited in the discussion. (not read: fetch limit)
- [Agent Design Is Still Hard](https://lucumr.pocoo.org/2025/11/21/agents-are-hard) — Armin's lessons from building agents: high-level SDK abstractions break with real tool use, so own the loop; manage caching explicitly, reinforce instructions in the loop, isolate failures in subagents, share a virtual file system between tools; testing and evals remain unsolved.
- [How Linux is built with Greg Kroah-Hartman](https://newsletter.pragmaticengineer.com/p/how-linux-is-built-with-greg-kroah) — Earlier episode on Linux kernel development. (not read: fetch limit)
- [Thoughts on slowing the F down](https://mariozechner.at/posts/2026-03-25-thoughts-on-slowing-the-fuck-down) — Mario argues undisciplined agent use removes the human bottleneck so small errors compound into unmanageable complexity; use agents for bounded, checkable, low-stakes tasks and write core architecture by hand.

## Packages and tools

- [Pi](https://pi.dev) — Minimalist, self-modifying coding agent harness · area: ai-llm
- [openclaw](https://www.npmjs.com/package/openclaw) — Personal AI agent built on Pi · area: ai-llm
- [Amp](https://ampcode.com) — Coding agent mentioned as an alternative harness · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source terminal coding agent · area: ai-llm
- [VibeTunnel](https://vibetunnel.sh) — Access terminal sessions from a browser, from the same circle of developers · area: cli-terminal
- [Chroma](https://www.trychroma.com) — Open-source vector database · area: databases-orms
- [Sentry](https://sentry.io) — Error monitoring (Armin's former employer) · area: observability
- [Stainless](https://www.stainless.com) — SDK generator from API specs · area: build-tooling

## Worth learning next

- Write your own small agent loop on a provider SDK to understand what harnesses like Pi and Claude Code do.
- Add explicit friction (required reviewers, SLO gates, migration checklists) to the critical paths of your backend services as agent-written code grows.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/building-pi-and-what-makes-self-modifying
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19dd9ac52676271d)
