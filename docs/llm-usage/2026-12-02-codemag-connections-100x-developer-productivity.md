---
title: "CODE Magazine: CODE Connections: What does 100x developer productivity look like?"
source: "CODE Magazine"
date: 2026-12-02
topic: llm-usage
tags: [coding-agents, legacy-code, spec-driven-development, data-engineering, debugging]
link: ""
gmail_thread: "1a23794e144aa028"
---

## Summary
This December CODE Connections newsletter is mostly a calendar of free webinars and January training classes on AI-assisted development, but it carries two practical blog posts. One shows how to make a safe, small fix in an unfamiliar codebase by having an AI agent trace visible behaviour back to its source while you log evidence and hypotheses. The other covers Project Osmos, Microsoft Fabric's data engineering agent in preview, which generates PySpark code, notebooks and lakehouse objects from a written spec.

## Key takeaways
- You do not need to read a whole repository to fix a bug: trace the visible behaviour back to the code with an agent, record evidence and hypotheses, and make one small tested change.
- Keeping a written log of evidence and hypotheses makes AI-assisted debugging reviewable.
- Fabric's data engineering agent builds PySpark notebooks and lakehouse objects from a specification; it is in preview.
- With spec-driven agents, the output is only as good as the spec, so a reusable spec template pays off.

## Links

### CODE Blogs

- [Software Archaeology with AI, Part 2: Make a Safe Change in an Unfamiliar Codebase](https://www.codemag.com/Blog/AIPractitioner/safe-change-unfamiliar-codebase) — John Miller fixes a real bug in an open-source Telegram bot by using an AI agent to trace behaviour to its source, logging evidence and hypotheses, and making one small tested change. (summary from the issue)
- [Project Osmos: Write a Spec, and an AI Agent Builds Your Fabric Lakehouse](https://www.codemag.com/Blog/fabric-intelligence/project-osmos-spec-driven-dev) — Ginger Grant shares her spec template, setup steps and the key lesson from testing Fabric's data engineering agent: the output is only as good as the spec. (summary from the issue)

## Packages and tools

- [Microsoft Fabric](https://www.microsoft.com/en-us/microsoft-fabric) — Analytics platform whose data engineering agent (Project Osmos) builds lakehouses from specs · area: databases-orms
- [PySpark](https://spark.apache.org/docs/latest/api/python/) — Python API for Apache Spark, the code the Fabric agent generates · area: databases-orms

## Worth learning next
- Practise an evidence log (observation, hypothesis, test) the next time you debug unfamiliar code with an agent.
- Write a spec template for agent-generated data pipelines that states inputs, outputs, schema and checks.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23794e144aa028)
