---
title: "\"Engineers are becoming sorcerers\" | The future of software development with OpenAI's Sherwin Wu"
source: "Lenny's Newsletter"
date: 2026-02-12
topic: llm-usage
tags: [coding-agents, codex, ai-code-review, engineering-management, bitter-lesson, podcast]
link: "https://www.lennysnewsletter.com/p/engineers-are-becoming-sorcerers"
gmail_thread: "19c5210cfdb081c6"
---

## Summary

Podcast episode with Sherwin Wu, who leads engineering for OpenAI's API platform, where about 95% of engineers use Codex and many run 10 to 20 agents in parallel. The episode covers how OpenAI cut code review time, how AI is changing what managers do, why the gap between AI power users and everyone else keeps widening, and why scaffolding built around today's model limits gets wiped out by the next model. The email carries the show notes; Lenny's written takeaways are cut off in the mail.

## Key takeaways

- At OpenAI's API platform roughly 95% of engineers use Codex and often supervise fleets of 10-20 parallel agents, so the engineer's job shifts toward directing, reviewing and integrating agent output.
- Code review was cut from 10-15 minutes to 2-3 minutes per review, which matters because review becomes the bottleneck once agents write most of the code.
- "Models will eat your scaffolding for breakfast": workarounds built for current model weaknesses (complex prompt chains, heavy orchestration) tend to become dead weight as models improve, echoing Sutton's Bitter Lesson, so build for where models are heading.
- The productivity gap between heavy AI users and everyone else is widening, and he sees the next 12-24 months as a window for engineers to leap ahead before the role fully changes.
- AI is also changing the manager role (the episode discusses how), not just individual contributors' work.

## Links

- [Codex](https://openai.com/codex) — OpenAI's coding agent that most of Sherwin's engineers use, in the cloud, CLI and IDE. (not read: fetch limit)
- [OpenAI's CPO on how AI changes must-have skills, moats, coding, startup playbooks (Kevin Weil)](https://www.lennysnewsletter.com/p/kevin-weil-open-ai) — Earlier Lenny episode with OpenAI's chief product officer on skills, moats and building products with AI. (not read: fetch limit)
- [OpenClaw](https://openclaw.ai) — Open-source personal agent project referenced in the conversation. (not read: fetch limit)
- [The creator of Clawd: "I ship code I don't read"](https://newsletter.pragmaticengineer.com/p/the-creator-of-clawd-i-ship-code) — Pragmatic Engineer interview with the creator of the Clawd/OpenClaw agent about building with agents without reading every line; filed as [its own note](../llm-usage/2026-01-28-pragmaticengineer-creator-of-clawd-ship-code-dont-read.md). (not read: fetch limit)
- [The Sorcerer's Apprentice (Dukas)](https://en.wikipedia.org/wiki/The_Sorcerer%27s_Apprentice_(Dukas)) — The symphonic poem behind the "engineers as sorcerers" image: magic that does the work but needs a master to control it. (not read: fetch limit)
- [Marc Andreessen: The real AI boom hasn't even started yet](https://www.lennysnewsletter.com/p/marc-andreessen-the-real-ai-boom) — Lenny episode with Marc Andreessen on why he thinks AI's impact is still early; filed as [its own note](../engineering-career/2026-01-29-lenny-marc-andreessen-real-ai-boom.md). (not read: fetch limit)
- [Nicolas Bustamante, "LLMs eat scaffolding for breakfast"](https://x.com/nicbstme/status/2015795605524901957) — The post that coined the phrase about model progress making scaffolding obsolete. (not read: failed)
- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Rich Sutton's essay arguing that general methods that scale with compute beat hand-built domain knowledge in the long run. (not read: fetch limit)
- [Overton window](https://en.wikipedia.org/wiki/Overton_window) — The idea of the range of ideas considered acceptable at a given time, used in the discussion of how fast norms about AI work are shifting. (not read: fetch limit)
- [Developers can now submit apps to ChatGPT](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt) — OpenAI's announcement opening app submissions for ChatGPT. (not read: fetch limit)
- [Responses API reference](https://platform.openai.com/docs/api-reference/responses) — OpenAI's API for stateful model responses with built-in tools, part of the platform Sherwin's team runs. (not read: fetch limit)
- [Agents SDK guide](https://platform.openai.com/docs/guides/agents-sdk) — OpenAI's framework for building multi-step, tool-using agents. (not read: fetch limit)
- [Introducing AgentKit](https://openai.com/index/introducing-agentkit) — OpenAI's toolkit for building, deploying and evaluating agents. (not read: fetch limit)
- [Structure and Interpretation of Computer Programs](https://www.amazon.com/Structure-Interpretation-Computer-Programs-Engineering/dp/0262510871) — Classic programming textbook recommended in the episode. (not read: fetch limit)
- [The Mythical Man-Month](https://www.amazon.com/Mythical-Man-Month-Software-Engineering-Anniversary/dp/0201835959) — Fred Brooks's essays on software project management, recommended in the episode. (not read: fetch limit)

## Packages and tools

- [Codex](https://openai.com/codex) — OpenAI's coding agent, used by about 95% of the API platform's engineers, often in parallel fleets. · area: ai-llm
- [OpenAI Agents SDK](https://www.npmjs.com/package/@openai/agents) — SDK for building tool-using agents with handoffs and guardrails. · area: ai-llm
- [OpenClaw](https://github.com/openclaw/openclaw) — Open-source personal AI agent mentioned in the episode. · area: ai-llm

## Worth learning next

- Working with several coding agents in parallel (separate worktrees, small scoped tasks) and keeping review fast.
- Designing LLM features so they don't lock in today's model workarounds: thin orchestration, evals that show when scaffolding can be removed.

## Source

- Issue on the web: https://www.lennysnewsletter.com/p/engineers-are-becoming-sorcerers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c5210cfdb081c6)
