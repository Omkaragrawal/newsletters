---
title: "Why Argon's price won't stay noble"
source: "The New Stack"
date: 2026-10-17
topic: ai-engineering
tags: [digest, model-selection, ai-cost, open-models, rag, agent-security]
link: ""
gmail_thread: "1a149f9c3c8ce3b1"
---

## Summary

The New Stack's weekly update (issue 542) frames the week's AI releases as a budgeting exercise. Gemini 4 Argon reached developers with a 1M-token budget shared between input and output and an introductory price that doubles after 30 November. Meta's Muse Spark Open weights come with licence conditions, and Anthropic explained why it replaced its Git infrastructure with an internal version control system called Scion after daily merges grew from about 2,500 to over 30,000. The reading list adds agent security, buildpacks for container security, and a RAG piece on query decomposition.

## Key takeaways

- Price the steady state, not the launch: Argon goes from $2/$10 to $4/$20 per million input/output tokens after the introductory period.
- "Open weights" licences can still require attribution and separate agreements for certain commercial providers, so review them before building on the model.
- Agent-driven merge volume (about 12x in four months at Anthropic) can outgrow standard Git hosting; Scion is internal and Anthropic says it won't suit most teams.
- A Claude Code-built Linux page cache patch showed 23x read throughput, but kernel reviewers found a race before merge, a reminder that AI-written concurrency code needs expert review.
- Agent security has to move from perimeter controls to checks at the moment an agent acts, because agents route around blocked paths.
- In RAG, query decomposition moves context starvation to the context packer; the allocation policy for the context budget matters more than retriever upgrades.

## Links

- [Gemini 4 Argon debuts with a unified 1M input/output token limit](https://thenewstack.io/gemini-4-argon-live/) — Google's new flagship reached the Gemini API at $2/$10 per million input/output tokens until 30 November, with one 1M-token limit covering input and output together. The piece covers its benchmark results, the safety work that kept unauthorised actions to about 2% in coding tests, and which Google plans include it.
- [Meta ships Muse Spark Open, its answer to China's best open-weight models](https://thenewstack.io/meta-muse-spark-open/) — An 816B open-weight model aimed at agentic work that beats US rivals and roughly matches the best Chinese models, though it trails them on some coding benchmarks. Its licence adds commercial conditions for large companies, and running it locally needs top-end Apple hardware.
- [Anthropic built its own git replacement for AI-scale coding. But you can't have it.](https://thenewstack.io/anthropic-scion-git-replacement/) — Claude-driven merge volume (over 30,000 a day) pushed Anthropic past its Git setup, so it built Scion, a version control system with a smaller footprint and faster fetches. Anthropic won't release it, but plans to share lessons with GitHub and GitLab.
- [Andrej Karpathy says only 5,000 people have seen what AI can really do](https://thenewstack.io/karpathy-levie-ai-capability-gap/) — Karpathy argues that most people only know chatbots while a small group uses frontier models and coding agents, so the capability gap is growing. Box CEO Aaron Levie sees agent swarms coming next but says most enterprises lack the setup to use them.
- [Linus Torvalds let Claude Code fix the Linux page cache. Then reviewers found a race.](https://thenewstack.io/torvalds-claude-code-kernel/) — Torvalds used Claude Code to remove a reference-counting bottleneck in the page cache and measured 23x read throughput. Reviewers spotted a race condition before merge, and kernel developer Kiryl Shutsemau is refining the approach.
- [Workday is using TypeSafe's Jev to build user interfaces on the fly](https://thenewstack.io/workday-is-using-typesafes-jev-to-build-user-interfaces-on-the-fly/) — Workday's Sana assistant now assembles each screen as the user types, with TypeSafe's Jev classification model choosing among Workday's existing components instead of an LLM drawing the UI. Jev answers in milliseconds from up to 255 options per question.
- [Microsoft Fabric is where AI agents learn how the business works](https://thenewstack.io/microsoft-fabric-agent-context/) — Microsoft is positioning Fabric as the context layer for agents, feeding Power BI semantic models into Copilot by default and adding ontologies with rules. It also covers real-time intelligence, two-way Salesforce integration and building apps inside Power BI.
- [The agent didn't break your controls. It went around them.](https://thenewstack.io/inside-out-agent-security/) — A sponsored piece arguing that perimeter controls fail because agents find other routes, so security should check each action and its authorisation at the moment the agent acts. It recommends a vendor-neutral checkpoint that works across agent frameworks.
- [How buildpacks help enterprises finally operate container security controls at scale](https://thenewstack.io/buildpacks-container-security-scale/) — Explains how buildpacks replace hand-written, drifting Dockerfiles with a centrally governed build that uses approved base images. They produce SBOMs automatically and make rebuilding for patches faster and more uniform.
- [Query decomposition doesn't fix context starvation — it just moves it](https://thenewstack.io/query-decomposition-context-starvation/) — In RAG, splitting a query into sub-intents raises recall, but the context packer then starves some intents of space. The author defines terms such as semantic dilution and context poisoning and argues that a fairer allocation policy beats retriever upgrades.
- [Dynatrace wants its AI agents to fix problems instead of adding alerts](https://thenewstack.io/dynatrace-arize-ai-observability/) — Podcast episode in which Dynatrace describes its Bluebox agent, which finds code problems and proposes fixes based on production data. Engineers still review changes, and more autonomy depends on trusting the underlying data.
- [Employees are vibe-coding their own apps. Cloudflare open-sources Void to give IT a handle on them](https://thenewstack.io/cloudflare-voidzero-void-vibe-coding/) — Four months after buying VoidZero, Cloudflare open-sourced Void, a self-hostable SDK, CLI and admin platform for deploying and controlling apps that employees build with AI. The article notes open questions about data exposure and the lack of required security reviews.

## Packages and tools

- [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/) — Google's flagship model, now in the Gemini API with a shared 1M-token input/output budget and introductory pricing until 30 November · area: ai-llm
- [@google/genai](https://www.npmjs.com/package/@google/genai) — Google Gen AI SDK for JavaScript, one of the SDKs that call Argon via the model id gemini-4-argon · area: ai-llm
- [google-genai (Python)](https://github.com/googleapis/python-genai) — Google Gen AI SDK for Python, also used to reach Argon through the Interactions API · area: ai-llm
- [Antigravity](https://antigravity.google) — Google's agentic coding platform, named as a place to use Argon for coding · area: ai-llm
- [Muse Spark Open](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) — Meta's 816B open-weight model for agentic tasks, with BF16 and NVFP4 weights and a licence that adds conditions for large commercial users · area: ai-llm
- [Kimi](https://www.kimi.com) — Moonshot AI's model family (Kimi K3), cited as one of the Chinese open-weight models Muse Spark Open is compared with · area: ai-llm
- [GLM (Z.ai)](https://z.ai) — Zhipu's GLM models (GLM 5.3), the other Chinese open-weight comparison point · area: ai-llm
- [Scion](https://thenewstack.io/anthropic-scion-git-replacement/) — Anthropic's internal Git replacement built for AI-scale merge volume; not released, so this links the article · area: devops-infra
- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's agentic coding CLI, used by Torvalds for the page cache patch and by Anthropic to build Scion · area: ai-llm
- [Jev (TypeSafe)](https://typesafe.ai/) — A "System One" model that returns typed decisions with probabilities; Workday uses it to pick UI components in real time · area: ai-llm
- [Microsoft Fabric](https://www.microsoft.com/en-us/microsoft-fabric) — Microsoft's data platform, now serving as the business-context layer for agents with semantic models and ontologies · area: databases-orms
- [Power BI](https://www.microsoft.com/en-us/power-platform/products/power-bi) — Microsoft's BI tool whose semantic models now feed Copilot, and which can host apps built on Fabric · area: databases-orms
- [Cloud Native Buildpacks](https://buildpacks.io) — Turns source code into container images without Dockerfiles, with approved base images and automatic SBOMs · area: build-tooling
- [LlamaIndex](https://www.llamaindex.ai) — RAG framework mentioned for its query decomposition support · area: ai-llm
- [LangChain](https://www.langchain.com) — LLM application framework also mentioned for query decomposition · area: ai-llm
- [Dynatrace](https://www.dynatrace.com) — Observability platform whose Bluebox agent proposes code fixes from production data · area: observability
- [Void](https://github.com/voidzero-dev/void) — Cloudflare's newly open-sourced SDK, CLI and self-hosted platform for building Vite apps and deploying them to Cloudflare Workers · area: devops-infra

## Worth learning next

- Context budget allocation strategies when packing retrieved chunks into a prompt
- Cloud Native Buildpacks for standardized, SBOM-producing container builds

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a149f9c3c8ce3b1)
