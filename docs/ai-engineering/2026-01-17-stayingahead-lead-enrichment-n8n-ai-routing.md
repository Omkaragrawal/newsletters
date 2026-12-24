---
title: "lead enrichment 101"
source: "Staying Ahead"
date: 2026-01-17
topic: ai-engineering
tags: [n8n, automation, llm-enrichment, human-in-the-loop, error-handling, webhooks]
link: "https://www.stayingahead.com/p/lead-enrichment-101"
gmail_thread: "19bcbcbaee8bd4b9"
---

## Summary

A hands-on walkthrough of replacing a manual weekly lead-qualification chore with an n8n workflow that uses an LLM to decide, not just move data. A webhook receives the demo-form submission, an HTTP node enriches the company from the email domain via the Clearbit API, a merge node combines both, an OpenAI (or Claude) node scores fit and urgency into JSON, and a switch node routes hot, medium and low leads to Slack/CRM alerts, nurture sequences or a polite decline. It ends with a simple rule for how much to let AI decide by stakes, and the two things that broke in production: messy real input and missing error handling.

## Key takeaways

- Classic automation (Zapier-style "if email contains X") only moves work to another inbox; putting an LLM node in the flow lets it read the whole message, score it and route it, removing the human step for low-stakes decisions.
- Decide automation level by stakes: low stakes fully automated (support routing, filtering obvious junk), medium stakes AI plus human checkpoint (AI scores leads, a human reviews 8+ before sales calls), high stakes AI assists only (pricing, legal, refunds, hiring).
- Normalise input before the model sees it: real submissions look like "JOHN SMITH!!!", "gmial.com" and "acme corp, inc."; a cleaning node fixed what clean test data hid.
- Enable "continue on fail" on every external API node, add retries and an error workflow that alerts Slack; one silent third-party outage caused 127 failed posts before anyone noticed.
- Make the LLM return structured JSON (for example a `fit_score`) so downstream nodes can branch on it with expressions like `{{ $json.fit_score }}`.

## Links

- [n8n](https://n8n.io/) — Open-source, self-hostable workflow automation platform with 400+ integrations and AI nodes; the issue's only content link (attached to its screenshots). (not read: from issue text)

## Packages and tools

- [n8n](https://n8n.io/) — Visual workflow automation with AI nodes, self-hosted or cloud; JSON flows between nodes via `{{ }}` expressions. · area: devops-infra
- [Zapier](https://zapier.com/) — Hosted app-to-app automation, contrasted as rule-based data movement. · area: devops-infra
- [Clearbit Company API](https://clearbit.com/) — Company enrichment by domain (size, industry, funding, tech stack). · area: utilities
- [HubSpot](https://www.hubspot.com/) — CRM the hot leads are written to. · area: utilities
- [Postman](https://www.postman.com/) — Used to send sample payloads to test the webhook. · area: testing

## Worth learning next

- Building the same webhook-enrich-score-route pipeline in Node.js with a queue (Kafka or SQS) and idempotent handlers.
- Structured outputs and schema validation for LLM decisions before acting on them.
- Human-in-the-loop review queues and confidence thresholds for LLM classification.

## Source

- Issue on the web: https://www.stayingahead.com/p/lead-enrichment-101 (returned "page not found" when checked)
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bcbcbaee8bd4b9)
