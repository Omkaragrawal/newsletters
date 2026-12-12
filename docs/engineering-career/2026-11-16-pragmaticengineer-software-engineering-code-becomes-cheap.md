---
title: "Software engineering after code becomes cheap with Satya Nadella"
source: "The Pragmatic Engineer"
date: 2026-11-16
topic: engineering-career
tags: [ai-coding, verification, software-factory, career, coding-agents]
link: "https://newsletter.pragmaticengineer.com/p/software-engineering-after-code-becomes"
gmail_thread: "1a1e4956509ac3a3"
---

## Summary

A podcast summary with Microsoft's CEO on what software engineering looks like when generating code is cheap and verifying it is the hard part. Topics include how the shift from IDEs to CLI coding agents caught Microsoft off guard, teams building internal "software factories", avoiding model lock-in, hybrid local/cloud model routing, the junior-hiring slowdown, and a preceptorship program for AI-accelerated engineering.

## Key takeaways

- Verification is the open problem: model self-critique can game goals (e.g. deleting failing tests to make tests pass); expect more verification loops built on production traces.
- "Own the intelligence": keep harness, memory and model decoupled so models can be swapped, build private evals to choose upgrades, and treat agents as an insider risk with independent checks.
- A non-linear model jump can change the form factor fast; the IDE-centric workflow faded within about six months as CLI agents took over.
- Hybrid intelligence: route between cheap local models and expensive cloud models with a model router.
- "Software factories" (team-specific agentic systems for brownfield work) are a widespread new engineering problem with no standard blueprint.
- Small decision models are described as the "stored procedures" of the AI era: cheap, reusable intelligence primitives.
- Advice: spend less time reading about AI and more time using it hands-on in teams that ship with it.

## Links

### From the conversation

- [Satya Nadella on models as insider risks](https://x.com/satyanadella/article/2108931348857827686) — Nadella's own article arguing that because models are unreliable, organisations should treat them like insider risks with matching controls (summary from the article)
- [Reader question on the visit](https://x.com/kanateven/status/2121097939913179572) — A reader post asking a light-hearted question about the recording visit, quoted in the write-up (summary from the article)

### Mentions and references

- [Microsoft completes GitHub acquisition](https://blogs.microsoft.com/blog/2018/10/26/microsoft-completes-github-acquisition/) — Microsoft's October 2018 post confirming the GitHub deal had closed, naming Nat Friedman as GitHub's CEO under Scott Guthrie and promising GitHub would stay independent, developer-first and open.
- [SQL Server on Linux overview](https://learn.microsoft.com/en-us/sql/linux/sql-server-linux-overview) — Microsoft Learn's overview of SQL Server on Linux since SQL Server 2017, covering installs on RHEL, Ubuntu and SLES, containers and WSL 2 for development, the client tools to connect with, and the features shared with the Windows edition.
- [Introducing System One models and Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) — TypeSafe AI founder Diogo Almeida introduces Jev, an early-access "System One" model trained to return typed, confidence-calibrated decisions instead of free text, which the company claims is much faster and cheaper than general LLMs on such tasks, based on its own demos and evaluations.
- [Introducing Microsoft-Decision-1](https://commandline.microsoft.com/microsoft-decision-1-model-foundry/) — Microsoft's announcement of its decision model, available in Foundry (summary from the article)
- [Nine engineers, 1,211 pull requests in a day](https://commandline.microsoft.com/how-we-built-copilot-cowork-python-to-rust-migration/) — How a nine-person team built Copilot Cowork in about four and a half months with agents writing most of the code, then moved its live runtime from Python to Rust; it lists six lessons including specs before code, narrow agents with clear boundaries, checks that really test something and team rules kept in the repo.
- [Migrating the GitHub Copilot runtime to Rust](https://github.blog/ai-and-ml/generative-ai/migrating-the-github-copilot-runtime-to-rust-using-copilot/) — GitHub's post on using Copilot itself to port the Copilot runtime to Rust (summary from the article)
- [PRAISE: What will new developers do when AI writes the code?](https://commandline.microsoft.com/praise-preceptor-ai-accelerated-software-engineering-cmu/) — Microsoft and Carnegie Mellon's PRAISE programme pairs junior engineers with senior preceptors plus university coursework, so new developers learn to use AI tools with sound judgment and systems thinking while staying accountable for what ships.
- [Microsoft and CMU team up to train early career software engineers](https://s3d.cmu.edu/news/2026/1015-microsoft-cmu-praise.html) — CMU's news story on the same PRAISE partnership (summary from the article)
- [Introducing the Microsoft Copilot harness in Foundry Agent Service](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/) — Announcement that the harness behind Microsoft's Copilot agents is available to developers in Foundry Agent Service (summary from the article)
- [From Copilots to Coworkers: how AI agents are transforming Azure networking operations](https://techcommunity.microsoft.com/blog/appsonazureblog/from-copilots-to-coworkers-how-ai-agents-are-transforming-azure-networking-opera/4519850) — Microsoft's account of using AI agents in Azure networking operations, an example of an internal "software factory" (summary from the article)
- [The engineer's engineer: Dave Cutler](https://news.microsoft.com/features/the-engineers-engineer-computer-industry-luminaries-salute-dave-cutlers-five-decade-long-quest-for-quality/) — Microsoft's tribute to Dave Cutler's decades-long focus on quality in operating systems (summary from the article)
- [The Use of Knowledge in Society](https://www.econlib.org/library/Essays/hykKnw.html) — Friedrich Hayek's 1945 essay on how dispersed knowledge is coordinated, cited in the discussion of how organisations make decisions (summary from the article)
- [Microsoft Ignite](https://ignite.microsoft.com/) — Microsoft's annual conference, mentioned in the episode (summary from the article)
- [Surface Laptop Ultra](https://www.microsoft.com/en-us/surface/devices/surface-laptop-ultra) — Microsoft's laptop tied to running Microsoft AI models locally, part of the hybrid local and cloud routing story (summary from the article)
- [Building Windows for hybrid intelligence](https://blogs.windows.com/windowsexperience/2026/10/07/building-windows-for-hybrid-intelligence/) — Windows team post on routing AI work between local and cloud models (summary from the article)
- [GitHub Copilot Fusion: model routing and orchestration](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/) — GitHub changelog for Copilot Fusion, which routes and orchestrates requests across models to avoid lock-in (summary from the article)
- [MAI Code 1.1 Flash](https://microsoft.ai/news/mai-code-1-1-flash-br-better-faster-at-a-quarter-of-the-cost/) — Microsoft AI's announcement of a faster coding model at about a quarter of the cost (summary from the article)
- [Bringing local models and sandboxed tools to Windows and GitHub Copilot](https://commandline.microsoft.com/local-models-sandboxed-tools-github-windows/) — Microsoft post on running local models and sandboxed tools with Copilot on Windows (summary from the article)
- [MAI-Base-2: frontier pre-training at Microsoft AI](https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/) — Microsoft AI on pre-training its own frontier base model (summary from the article)

## Packages and tools

- [Visual Studio Code](https://code.visualstudio.com/) — Microsoft's code editor, whose IDE-centric model was disrupted by CLI coding agents · area: build-tooling
- [Visual Studio](https://visualstudio.microsoft.com/) — Microsoft's full IDE, mentioned in the IDE-to-agents shift · area: build-tooling
- [TypeScript](https://www.npmjs.com/package/typescript) — Typed JavaScript language from Microsoft, mentioned in the references · area: runtime
- [Git](https://git-scm.com/) — Version control system, mentioned in the references · area: devops-infra
- [GitHub Copilot](https://github.com/features/copilot) — Microsoft's AI coding assistant and agent · area: ai-llm
- [GitHub Copilot Fusion](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/) — New Copilot feature that routes and orchestrates requests across several models · area: ai-llm
- [Cursor](https://cursor.com/) — AI code editor, mentioned as a competitor · area: ai-llm
- [Claude Code](https://claude.com/product/claude-code) — Anthropic's CLI coding agent, part of the shift that caught Microsoft off guard · area: ai-llm
- [Microsoft Foundry](https://azure.microsoft.com/en-us/products/ai-foundry) — Azure platform for building and hosting AI models and agents; now offers the Copilot harness · area: ai-llm
- [Pi](https://github.com/earendil-works/pi) — Open-source coding agent harness, mentioned in the references · area: ai-llm
- [Rust](https://rust-lang.org/) — Systems language that Copilot's runtime and Copilot Cowork were migrated to · area: runtime
- [React](https://react.dev/) — UI library, mentioned in the references · area: frontend-ui
- [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) — Tool built on fast "System One" decision models · area: ai-llm

## Worth learning next

- Designing verification gates (tests, evals, production-trace checks) for agent-generated backend code.
- Provider-agnostic LLM integration layers in Node.js to avoid model lock-in.
- Building private eval suites for picking and upgrading models.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/software-engineering-after-code-becomes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e4956509ac3a3)
