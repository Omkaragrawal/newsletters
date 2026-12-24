---
title: "What Happens When Your Coding Agent Actually Knows Your Architecture?"
source: "The System Design Newsletter"
date: 2026-07-20
topic: llm-usage
tags: [notebooklm, grounding, adr, claude-code, code-review, context-engineering]
link: "https://newsletter.systemdesign.one/p/how-to-use-notebooklm"
gmail_thread: "19f7f4e99a87e1b5"
---

## Summary

Guest author Gencay shows how to use Google's NotebookLM as a grounded, cited knowledge layer for engineering docs and connect it to Claude Code. A notebook is loaded with Backstage's public architecture decision records (ADRs), docs and pull requests; NotebookLM retrieves matching passages, passes only those to Gemini and returns answers with line-level citations. Through the unofficial notebooklm-py CLI, a Claude Code agent queries the notebook on each pull request or design doc to check it against recorded decisions, and a scheduled routine reports weekly which merged PRs drift from the ADRs. The free email ends before the section on where this approach wins and loses.

## Key takeaways

- Put your ADRs, runbooks and merged PRs into one grounded notebook and have the coding agent ask it "does this change follow our recorded decisions?" on every PR; it flags violations with the exact record, before a human reviews.
- One prompt line ("If the answer is not explicitly supported by the provided sources, respond only with: Not in source.") keeps answers inside the uploaded material.
- Cited answers turn trust into a two-second check: each claim links to the highlighted source line.
- A study across 300 documents found NotebookLM fabricated in about 13% of answers versus about 40% for general chat models on the same sources.
- Scope is per notebook (no cross-notebook recall), which is what makes it safe as a read layer under an agent; sources can be up to about 500,000 words each and chat uses a 1M-token context.
- The same query pattern covers PR review, design review before the meeting, starting a feature spec from past decisions, and debugging against past incidents.
- A good automated report says "nothing to report" when sources are empty instead of inventing results; the first weekly run did exactly that.

## Links

- [LearnAIWithMe (guest author Gencay)](https://www.learnwithmeai.com/welcome) — The guest author's publication of hands-on AI builds, published three times a week. (not read: fetch limit)
- [NotebookLM](https://notebooklm.google/) — Google's source-grounded research notebook; create a notebook and add sources from files, websites, Drive or pasted text. (not read: fetch limit)
- [Hallucination comparison study](https://arxiv.org/abs/2509.25498) — Paper behind the 13% vs 40% hallucination figures for NotebookLM against ChatGPT and Gemini on a 300-document reporting task. (not read: fetch limit)
- [notebooklm-py](https://github.com/teng-lin/notebooklm-py) — Unofficial Python CLI that lets an agent such as Claude Code authenticate once and query NotebookLM notebooks. (not read: fetch limit)

### Backstage sources loaded into the notebook

- [Backstage architecture decision records](https://backstage.io/docs/architecture-decisions/) — Index of Backstage's public ADRs (ADR001 to ADR009), used as the stand-in team knowledge base. (not read: fetch limit)
- [ADR005: catalog core entities](https://backstage.io/docs/architecture-decisions/adrs-adr005/) — The record the agent cited: the catalog rests on Components, APIs and Resources, so a datastore is a Resource, not a new entity kind. (not read: fetch limit)
- [Backstage architecture overview](https://backstage.io/docs/overview/architecture-overview/) — Core architecture docs included as sources. (not read: fetch limit)
- [Backstage backend system architecture](https://backstage.io/docs/backend-system/architecture/index/) — Backend system design docs included as sources. (not read: fetch limit)
- [TechDocs architecture](https://backstage.io/docs/features/techdocs/architecture/) — Docs-as-code feature architecture, included as a source. (not read: fetch limit)
- [Backstage deployment](https://backstage.io/docs/deployment/) — Deployment docs included as a source. (not read: fetch limit)
- [Backstage ADRs on GitHub](https://github.com/backstage/backstage/tree/master/docs/architecture-decisions) — The same decision records in the repo, alongside the project's pull requests. (not read: fetch limit)

## Packages and tools

- [NotebookLM](https://notebooklm.google/) — Google's source-grounded Q&A over your own documents, with citations, running on Gemini · area: ai-llm
- [notebooklm-py](https://github.com/teng-lin/notebooklm-py) — Unofficial CLI and Python client for NotebookLM, usable from coding agents · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's coding agent; here it queries the notebook and runs a scheduled weekly routine · area: ai-llm
- [Backstage](https://backstage.io/) — Spotify's open-source developer portal, whose public ADRs serve as the example knowledge base · area: devops-infra

## Worth learning next

- Writing ADRs for your own services so an agent has something concrete to check PRs against.
- Building a small RAG-with-citations check in CI for a Node.js repo, and comparing it with an off-the-shelf grounded tool.
- Grounding prompts and refusal lines ("Not in source") to cut hallucination in internal tools.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-to-use-notebooklm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f7f4e99a87e1b5)
