---
title: "How OpenAI Builds Infrastructure Teams"
source: "Engineering Leadership (Gregor Ojstersek)"
date: 2026-07-10
topic: engineering-career
tags: [platform-engineering, infrastructure, prioritization, openai, engineering-leadership, ai-generated-code]
link: "https://newsletter.eng-leadership.com/p/how-openai-builds-infrastructure"
gmail_thread: "19f4c7d81776a52b"
---

## Summary

Gregor Ojstersek shares a conversation with OpenAI's VP of Applied Infrastructure and its head of Data Infrastructure about how infrastructure teams are organised and run. OpenAI splits infrastructure into five pillars and treats internal infrastructure as a product whose customers are other teams. The free part covers the pillars, why infra teams lean less on AI-generated code, and how they prioritise and unblock teams; the challenges (growth pace, unpredictability, AI-generated PR volume), hiring profile and success metrics are for paid subscribers.

## Key takeaways

- Treat infrastructure as a product: internal teams are customers, so aim to say yes, then negotiate scope (for example ship 4 of 5 asks next week) instead of refusing.
- When an ask is far from the roadmap, build a quick, replaceable unblocker first, then run a 1 to 3 month project for the proper solution and swap it in.
- Infra teams use less AI-generated code than product teams because one mistake can block every other team; they want to understand every line.
- OpenAI's five infra pillars: developer productivity, compute (GPU fleet), networking and storage, observability, and data infrastructure.
- Data infrastructure powers the feedback loop that improves models and products; an internal data agent lets anyone ask data questions without waiting on a dashboard.
- Infra quality shows up directly in user experience (response speed, reliability) and must be balanced against compute cost.

## Links

- [How OpenAI's Codex tech lead does AI-assisted engineering](https://newsletter.eng-leadership.com/p/how-openai-codex-tech-lead-does-ai) — Gregor's earlier article from the same visit, on how the Codex open-source tech lead works with AI. (not read: fetch limit)
- [Inside our in-house data agent](https://openai.com/index/inside-our-in-house-data-agent/) — OpenAI's post on the internal agent that answers employees' data questions directly. (not read: fetch limit)

## Worth learning next

- Platform engineering as a product: internal SLAs, intake and roadmap negotiation with consuming teams.
- Designing temporary unblockers behind clean interfaces so they can be replaced later.

## Source

- Issue on the web: https://newsletter.eng-leadership.com/p/how-openai-builds-infrastructure
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f4c7d81776a52b)
