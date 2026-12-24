---
title: "DHH's new way of writing code"
source: "The Pragmatic Engineer"
date: 2026-04-08
topic: llm-usage
tags: [ai-coding-agents, developer-workflow, podcast, cli, junior-engineers, small-teams]
link: "https://newsletter.pragmaticengineer.com/p/dhhs-new-way-of-writing-code"
gmail_thread: "19d6e1f13fb24f91"
---

## Summary

Podcast episode with David Heinemeier Hansson (Ruby on Rails, 37signals) on how he went from typing every line by hand to an agent-first workflow in six months. He explains the tmux setup he now uses, why Rails suits agents, why 37signals is building a CLI for every product, and why AI helps senior engineers far more than juniors. The episode also covers 37signals' designer-heavy team model and why its Shape Up cycle now feels too slow.

## Key takeaways

- The shift came from agent harnesses plus strong models (Opus 4.5), not autocomplete: agents now produce code DHH merges with little or no change, while his quality bar stays the same.
- Workflow: tmux with a fast model (Gemini 2.5) in one split and a slow, stronger model (Opus) in another, with Neovim and Lazygit in the middle for reviewing diffs.
- Opinionated, token-efficient frameworks with built-in testing (Rails) work well for agents: tests let the agent check itself and the output stays readable for fast human review.
- CLIs are the best agent interface: chain the product CLI, the GitHub CLI and Sentry so an agent can read errors, write a fix, open a PR and report back.
- Agents make previously "not worth it" work cheap: a 37signals engineer cut P1 request latency from 4 ms to under 0.5 ms.
- Seniors gain the most because they can judge if agent output is production-ready; juniors' agent code still needs review before shipping.
- 37signals runs about 20 engineers and 10 designers; designers also act as PMs and build first versions, a model AI tools may spread industry-wide.
- Guard against burnout: the dopamine loop of shipping with agents is real, so DHH keeps eight hours of sleep.

## Links

### Pragmatic Engineer deep dives for this episode

- [Are AI agents actually slowing us down?](https://newsletter.pragmaticengineer.com/p/are-ai-agents-actually-slowing-us) — Argues that heavy agent use coincides with sloppier software, outages and slower shipping, citing AI-linked incidents and companies tracking AI usage in reviews; suggests architecture judgment and renewed QA as fixes. (partly read: paywall)
- [How Claude Code is built](https://newsletter.pragmaticengineer.com/p/how-claude-code-is-built) — Traces Claude Code from a late-2024 prototype to $500M+ annualised revenue and its deliberately thin TypeScript/React architecture that lets the model do most of the work. (partly read: paywall)
- [The future of software engineering with AI: six predictions](https://newsletter.pragmaticengineer.com/p/the-future-of-software-engineering-with-ai) — Leaders at a summit and workshop report uneven AI adoption: healthy orgs improve, dysfunctional ones get worse faster, and teams are shrinking. (partly read: paywall)
- [The AI Engineering Stack](https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack) — Excerpt from Chip Huyen's AI Engineering describing the three layers (application, model development, infrastructure) and how AI engineering is closer to full-stack work than classic ML.
- [Mitchell Hashimoto's new way of writing code](https://newsletter.pragmaticengineer.com/p/mitchell-hashimoto) — HashiCorp's history plus how agents changed Hashimoto's workflow, open source moving to default-deny trust, and whether Git must evolve.
- [How Linux is built with Greg Kroah-Hartman](https://newsletter.pragmaticengineer.com/p/how-linux-is-built-with-greg-kroah) — Kernel maintainer hierarchy built on trust, email-and-git workflow, nine-week release cycle, stable/LTS releases and Rust adoption.

### Mentioned in the episode

- [DHH on the Lex Fridman Podcast #474](https://lexfridman.com/dhh-david-heinemeier-hansson) — The July 2025 episode where DHH said he typed all his code himself; covers programming, AI, productivity and parenting.
- [Reflexive AI usage is a baseline expectation at Shopify](https://x.com/tobi/status/1909251946235437514) — Tobi Lütke's memo making AI use part of how Shopify staff are expected to work. (not read: failed)
- [Agent first, agent native (Basecamp)](https://basecamp.com/agents) — Basecamp's page for connecting ChatGPT, Claude and other assistants to an account, with a CLI and hosted server for coding agents; access mirrors the user's own and can be read-only.
- [Shape Up: Stop Running in Circles and Ship Work that Matters](https://basecamp.com/shapeup) — 37signals' free book on six-week shaped cycles, which DHH now says needs rewriting for AI speed. (not read: fetch limit)
- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Rich Sutton's essay that general methods riding compute beat hand-built domain knowledge, cited in the AI discussion. (not read: fetch limit)
- [Real-world engineering challenges: building Cursor](https://newsletter.pragmaticengineer.com/p/cursor) — Earlier deep dive into how Cursor is engineered. (not read: fetch limit)
- [Building a best-selling game with a tiny team, with Jonas Tyroller](https://newsletter.pragmaticengineer.com/p/thronefall) — Episode on shipping a hit game with two people. (not read: fetch limit)
- [The creator of Clawd: "I ship code I don't read"](https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code) — Episode with the OpenClaw creator on shipping agent-written code without line-by-line review. (not read: fetch limit)
- [TDD, AI agents and coding with Kent Beck](https://newsletter.pragmaticengineer.com/p/tdd-ai-agents-and-coding-with-kent) — Kent Beck on test-driven development as a guardrail when coding with agents. (not read: fetch limit)
- [From IDEs to AI Agents with Steve Yegge](https://newsletter.pragmaticengineer.com/p/from-ides-to-ai-agents-with-steve) — Yegge on vibe coding, his Gas Town agent orchestrator, and why AI amplifies rather than replaces engineers while adding new tech debt.
- [Scaling Uber with Thuan Pham](https://newsletter.pragmaticengineer.com/p/scaling-uber-with-thuan-pham-ubers) — Uber's first CTO on scaling the company's engineering. (not read: fetch limit)
- [Zoltán Hosszú applying to 37signals](https://zoltan.co/37signals) — A designer's application site, cited as an example of standing out when applying to 37signals. (not read: fetch limit)
- [Jevons paradox](https://en.wikipedia.org/wiki/Jevons_paradox) — Efficiency gains raising total consumption, used to argue cheaper code means more software, not less work. (not read: fetch limit)

## Packages and tools

- [tmux](https://github.com/tmux/tmux/wiki) — Terminal multiplexer DHH uses to run two models side by side · area: cli-terminal
- [Neovim](https://neovim.io) — Editor at the centre of DHH's setup for reviewing agent diffs · area: cli-terminal
- [Lazygit](https://github.com/jesseduffield/lazygit) — Terminal UI for git, used to review diffs · area: cli-terminal
- [Claude Code](https://code.claude.com) — Anthropic's terminal coding agent · area: ai-llm
- [OpenCode](https://opencode.ai) — Open-source terminal coding agent · area: ai-llm
- [OpenClaw](https://openclaw.ai) — Open-source personal agent mentioned in the episode · area: ai-llm
- [Kimi K2.5](https://kimik2ai.com/k2.5) — Open-weights model mentioned as a capable alternative · area: ai-llm
- [Ruby on Rails](https://rubyonrails.org) — Web framework DHH calls token-efficient and agent-friendly · area: web-frameworks
- [Omarchy](https://omarchy.org) — DHH's opinionated Arch Linux + Hyprland setup · area: devops-infra
- [Hyprland](https://hypr.land) — Tiling Wayland compositor used by Omarchy · area: utilities
- [Sentry](https://sentry.io) — Error tracking with a CLI agents can chain · area: observability
- [Fizzy](https://www.fizzy.do) — 37signals' newer kanban-style product · area: utilities

## Worth learning next

- Build a small CLI for one of your own Node.js services so a coding agent can query state and act on it (the "CLI as agent interface" idea).
- Set up a two-model workflow (fast model for quick edits, strong model for planning) and a tight diff-review loop.
- How to review agent output at speed: tests as the agent's self-check, small PRs, readable conventions.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/dhhs-new-way-of-writing-code
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d6e1f13fb24f91)
