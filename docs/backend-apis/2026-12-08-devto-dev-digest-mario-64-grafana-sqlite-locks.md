---
title: "DEV Community: Mario 64 in Grafana, a browser god game, SQLite locks, and more!"
source: "DEV Community"
date: 2026-12-08
topic: backend-apis
tags: [background-jobs, idempotency, sqlite, modular-monolith, opentelemetry, digest]
link: ""
gmail_thread: "1a257d656f767266"
---

## Summary
This weekly DEV Community newsletter introduces the CodeNewbie Podcast's Season 28 premiere on shipping with AI and then lists seven favourite posts, several of them squarely backend. The picks include a BullMQ lab that breaks one order seven ways (double charges, lost jobs, retries), what SQLite's WAL mode and busy_timeout really fix when eight processes write at once, a measured case for the modular monolith, and a Windows timing bug traced from Kubernetes into OpenJDK. Others cover agent memory drift, a browser civilisation sim with no server or LLM, and Super Mario 64 visualised with OpenTelemetry and Grafana.

## Key takeaways
- Background jobs need idempotency keys and careful retry settings, or a retried payment job can charge a customer twice.
- In SQLite, WAL mode lets readers proceed during a write and busy_timeout makes writers wait instead of failing at once, but there is still only one writer at a time.
- Measure how modular your backend really is before choosing microservices; a well-structured modular monolith often gives the benefits without the operational cost.
- Removing a `Thread.sleep()` can expose platform clock differences, such as timer resolution on Windows.
- Agents can "remember" things that never happened when what the model was told drifts from what the code actually did; keep tool results and state as the source of truth.

## Links

- [What Breaks After You Ship With AI](https://dev.to/codenewbie/what-breaks-after-you-ship-with-ai-1bb6) — The CodeNewbie Season 28 premiere, with The StoryGraph's co-founder on adding AI that respects AI sceptics and a student team on what broke after launching a job board built with AI. (summary from the issue)

### Top 7

- [Reliable Background Jobs in Node.js with BullMQ: Paid Twice, Still No Cake](https://dev.to/shubhradev/reliable-background-jobs-in-nodejs-with-bullmq-paid-twice-still-no-cake-18il) — A hands-on lab that breaks one bakery order seven ways, with lessons on double charges, lost jobs and retries. (summary from the issue)
- [How a browser god game simulates 45 eras of language and religion with no server and no LLM](https://dev.to/mhomsi/how-a-browser-god-game-simulates-45-eras-of-language-and-religion-with-no-server-and-no-llm-41ah) — A civilisation sim where tribes invent their own words and faiths from a few simple rules. (summary from the issue)
- [The Modular Monolith Is What You Actually Want](https://dev.to/polliog/the-modular-monolith-is-what-you-actually-want-5ec) — Rethinks monolith versus microservices by measuring how modular a real open-source backend is. (summary from the issue)
- [What SQLite does when two processes write at once](https://dev.to/remdore/what-sqlite-does-when-two-processes-write-at-once-59m0) — Experiments with eight processes writing to one file to show what WAL mode and busy_timeout actually fix. (summary from the issue)
- [From Kubernetes to OpenJDK: Investigating a timing issue on Windows](https://dev.to/flrnd/from-kubernetes-to-openjdk-investigating-a-timing-issue-on-windows-1b4p) — How removing one `Thread.sleep()` led into Windows clocks and the OpenJDK source. (summary from the issue)
- [Your agent remembers things that never happened](https://dev.to/kidkender/your-agent-remembers-things-that-never-happened-53bg) — Two agent bugs where what the model was told drifted from what the code actually did. (summary from the issue)
- [Super Mario Pipeline Edition: Visualizing Mario 64 with OpenTelemetry and Grafana](https://dev.to/otherwise-guru/super-mario-pipeline-edition-visualizing-mario-64-with-opentelemetry-and-grafana-3jfj) — Turns Mario's jumps, falls and routes into logs, metrics and traces, with notes on what instrumentation really takes. (summary from the issue)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/t/top7) — DEV's tag page for the weekly Top 7 roundups. (summary from the issue)

## Packages and tools

- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-backed job queue for Node.js, used in the double-charge and retry lab · area: messaging-queues
- [SQLite](https://sqlite.org/) — Embedded database whose WAL mode and busy_timeout are tested with concurrent writers · area: databases-orms
- [OpenTelemetry](https://opentelemetry.io/) — Vendor-neutral standard for logs, metrics and traces used to instrument the game · area: observability
- [Grafana](https://grafana.com/) — Dashboards that visualise the Mario 64 telemetry · area: observability
- [Kubernetes](https://kubernetes.io/) — Container orchestrator where the Windows timing investigation began · area: devops-infra
- [OpenJDK](https://openjdk.org/) — Open-source Java implementation whose source was traced for the timing issue · area: runtime

## Worth learning next
- Add idempotency keys and exactly-once side-effect handling to your BullMQ or other queue consumers.
- Read SQLite's WAL and locking documentation before using it for multi-process writes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a257d656f767266)
