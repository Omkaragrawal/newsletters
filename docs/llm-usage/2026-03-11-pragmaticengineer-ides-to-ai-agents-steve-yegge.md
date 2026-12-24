---
title: "From IDEs to AI Agents with Steve Yegge"
source: "The Pragmatic Engineer"
date: 2026-03-11
topic: llm-usage
tags: [coding-agents, ai-adoption, agent-orchestration, vibe-coding, podcast]
link: "https://newsletter.pragmaticengineer.com/p/from-ides-to-ai-agents-with-steve"
gmail_thread: "19cdddc6e4c39192"
---

## Summary

Podcast episode (audio restored) of Gergely Orosz's conversation with Steve Yegge, recorded at the Future of Software Development workshop in Utah; an earlier written deepdive covered the same talk. Yegge argues hand-written code will fade, that engineers should move up his eight-level AI adoption ladder towards running parallel agents, and talks about his book Vibe Coding and his agent orchestrator Gas Town (which he says most developers should not use yet). Gergely lists nine observations, from "slot machine programming" to why monoliths block enterprise AI adoption.

## Key takeaways

- Monoliths cap AI usefulness: agents work well up to roughly half a million to a few million lines of code, so a codebase that cannot be split into context-sized pieces gets little from them.
- Prototype-as-product is replacing build-then-discard: teams generate many prototypes (even 20 implementations of one thing, "slot machine programming") and ship the best; Claude Cowork reportedly went from prototype to launch in 10 days.
- Yegge's eight levels run from no AI to multi-agent orchestration; most engineers sit at levels 1-2 (IDE suggestions plus careful review), which he expects to fall behind.
- The "Dracula effect": AI takes the easy tasks, leaving only high-intensity thinking, so people may manage about three hours a day at full speed, though with far higher output.
- SaaS products without platforms and APIs (his example: Zendesk) risk being replaced by bespoke AI-built tools.
- Learning to run parallel agents pays off even if models stop improving: the gains now come from orchestration layers, not smarter models.
- What engineers must know keeps shifting (assembly in the 1990s, not today); understanding how systems evolve outlasts any single tool.

## Links

### Context and related deepdives

- [The Future of Software Development (Martin Fowler)](https://www.martinfowler.com/bliki/FutureOfSoftwareDevelopment.html) — Page on the Thoughtworks-hosted workshop where the episode was recorded. (not read: fetch limit)
- [Steve Yegge on AI Agents and the Future of Software Engineering](https://newsletter.pragmaticengineer.com/p/steve-yegge-on-ai-agents-and-the) — The earlier written deepdive of the same conversation, published because the original audio was poor. (not read: fetch limit)
- [Vibe coding as a software engineer](https://newsletter.pragmaticengineer.com/p/vibe-coding-as-a-software-engineer) — Earlier Pragmatic Engineer piece on what vibe coding means for professional developers. (not read: fetch limit)
- [The Full Circle of Developer Productivity with Steve Yegge](https://newsletter.pragmaticengineer.com/p/steve-yegge) — An older interview with Yegge on developer productivity across his Amazon and Google years. (not read: fetch limit)
- [AI Tooling for Software Engineers in 2026](https://newsletter.pragmaticengineer.com/p/ai-tooling-2026) — The newsletter's survey of which AI tools developers use; cited for Claude Code's popularity. (not read: fetch limit)
- [The AI Engineering Stack](https://newsletter.pragmaticengineer.com/p/the-ai-engineering-stack) — Deepdive on the layers of tooling used to build AI products. (not read: fetch limit)
- [Amazon, Google and Vibe Coding with Steve Yegge](https://newsletter.pragmaticengineer.com/p/amazon-google-and-vibe-coding-with) — A previous podcast episode with Yegge. (not read: fetch limit)
- [Building Claude Code with Boris Cherny](https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny) — Episode with Claude Code's creator on how the tool was built. (not read: fetch limit)

### Mentioned in the episode

- [Welcome to Gas Town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04) — Yegge's post introducing his multi-agent orchestrator. (not read: fetch limit)
- [Execution in the Kingdom of Nouns](https://steve-yegge.blogspot.com/2006/03/execution-in-kingdom-of-nouns.html) — Yegge's classic 2006 essay mocking Java's noun-heavy design where verbs (functions) can't stand alone. (not read: fetch limit)
- [Rich Programmer Food](https://steve-yegge.blogspot.com/2007/06/rich-programmer-food.html) — Yegge's 2007 essay arguing every programmer should learn how compilers work. (not read: fetch limit)
- [The Borderlands Gun Collector's Club](https://steve-yegge.blogspot.com/2012/03/borderlands-gun-collectors-club.html) — Yegge's 2012 post on game loot mechanics, raised in the episode's discussion of gamification and stickiness. (not read: fetch limit)
- [The death of the junior developer](https://sourcegraph.com/blog/the-death-of-the-junior-developer) — Yegge's Sourcegraph post on how AI changes entry-level engineering work. (not read: fetch limit)
- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Rich Sutton's essay that general methods which scale with compute beat hand-built domain knowledge over time. (not read: fetch limit)
- [Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph) — Geoffrey Huntley's post on running a coding agent in a simple repeated loop until the task is done. (not read: fetch limit)
- [The 9-9-6 work schedule could be coming to your workplace soon](https://www.forbes.com/sites/bryanrobinson/2025/08/04/the-9-9-6-work-schedule-could-be-coming-to-your-workplace-soon) — Forbes piece on the spread of 9am-9pm, six-day weeks, discussed alongside AI productivity pressure. (not read: fetch limit)
- [Vibe Coding (book)](https://itrevolution.com/product/vibe-coding-book) — Yegge's book with Gene Kim on building software with AI. (not read: fetch limit)
- [Purely Functional Data Structures](https://www.amazon.com/Purely-Functional-Data-Structures-Okasaki/dp/0521663504) — Chris Okasaki's book, mentioned in the episode. (not read: fetch limit)

## Packages and tools

- [Gas Town](https://github.com/steveyegge/gastown) — Yegge's open source multi-agent coding orchestrator; he advises most developers not to use it yet · area: ai-llm
- [Claude Code](https://claude.com/product/claude-code) — Anthropic's terminal coding agent, cited as widely popular among developers · area: ai-llm
- [Claude Cowork](https://claude.com/product/cowork) — Anthropic's agent workspace that Yegge sees as the return of the IDE as an agent-management surface · area: ai-llm
- [Craft Agents](https://agents.craft.do) — Agent workspace product mentioned as part of the new conversational IDE wave · area: ai-llm
- [Dolt](https://www.dolthub.com) — SQL database with Git-style versioning (branch, diff, merge) · area: databases-orms
- [Auphonic](https://auphonic.com) — Audio post-production service used to repair the episode's recording · area: utilities
- [Moltbook](https://www.moltbook.com) — Social network for AI agents mentioned in the conversation · area: ai-llm
- [Git GUIs](https://git-scm.com/tools/guis) — List of graphical Git clients, raised in the IDE discussion · area: cli-terminal

## Worth learning next

- Splitting a Node.js monolith into modules or services small enough for an agent's context, and how that interacts with AI-assisted refactoring.
- Running two or three coding agents in parallel (worktrees, branch per agent) and reviewing their output efficiently.
- Agent loop patterns such as the "Ralph" loop and when they beat interactive pairing.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/from-ides-to-ai-agents-with-steve
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cdddc6e4c39192)
