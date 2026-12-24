---
title: "[Hands-on] Collapse CRM Pipelines into One Table"
source: "Daily Dose of Data Science"
date: 2026-06-03
topic: ai-engineering
tags: [agentic-workflows, data-enrichment, workflow-automation, self-hosting, ocr]
link: "https://blog.dailydoseofds.com/p/hands-on-collapse-crm-pipelines-into"
gmail_thread: "19e8a39d80baa8a8"
---

## Summary

The issue argues that a database table is a passive store, so multi-step enrichment pipelines (enrich a lead, score it, trigger a follow-up) end up as separate services glued together with webhooks and sync jobs. It walks through Sim, an open-source agentic workflow workspace, where a table column can run an enrichment or a whole workflow against its row and write the outputs back to the same row. Columns can watch other columns, so a chain such as enrich, AI score, human approval and next action lives inside one table. It opens with a short item on Datalab's Surya OCR model.

## Key takeaways

- The scoring logic in a CRM pipeline is trivial; the cost is the glue (a service, a webhook and a write-back path) that multiplies with every step.
- A workflow column receives the whole row (column names and values) as input and writes chosen outputs back to named columns on that row.
- Gate runs with auto-run conditions (for example, only score once industry and description are filled) so incomplete rows never trigger model calls.
- Chaining columns gives a human-in-the-loop gate: an AI column writes reasoning, a reviewer flips an "approved" field, and that change fires the next workflow.
- Worth it only for multi-step, dependent chains; a single enrichment step is simpler as a spreadsheet plus one API call.
- Treat vendor claims (here, data-source parity with Clay) as unverified until tested on real records.
- Surya OCR: about 650M parameters, 91 languages, around 5 pages/s on an RTX 5090, 83.3% on the olmOCR benchmark (best under 3B), runs on CPU, GPU or MPS.

## Links

- [Surya (GitHub)](https://github.com/datalab-to/surya) — Datalab's open-source document toolkit for OCR, layout detection, reading order and table extraction in 90+ languages; the current model is a single roughly 689M-parameter network handling layout, OCR and tables together.
- [Sim (GitHub)](https://github.com/simstudioai/sim) — Apache-2.0 platform for building, shipping and monitoring AI agents and workflows, about 30k stars, self-hostable with Docker.
- [Sim docs: Mothership and Tables](https://docs.sim.ai) — Documentation for Sim's natural-language builder and its tables, enrichment columns and workflow columns. (not read: fetch limit)

## Packages and tools

- [Sim](https://github.com/simstudioai/sim) — Open-source visual workspace for agentic workflows with tables whose columns can run workflows · area: ai-llm
- [Surya](https://github.com/datalab-to/surya) — OCR and document layout model with table, math and handwriting support · area: ai-llm
- [Clay](https://www.clay.com) — Commercial data enrichment tool used as the comparison point · area: utilities

## Worth learning next

- Database triggers and change-data-capture (Postgres LISTEN/NOTIFY, Debezium to Kafka) as the code-first version of "a column that fires when another changes".
- Designing idempotent per-row enrichment jobs with retries and partial results.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/hands-on-collapse-crm-pipelines-into
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e8a39d80baa8a8)
