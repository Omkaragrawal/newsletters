---
title: "Job Scheduler — System Design"
source: "Better Engineering from Better Engineers"
date: 2026-12-11
topic: system-design
tags: [job-scheduler, cron, exactly-once, distributed-locks, retries]
link: "https://betterengineers.substack.com/p/job-scheduler-system-design"
gmail_thread: "1a264d85428c3064"
---

## Summary

The first part of a design for a distributed job scheduler (the email stops at the data model). It frames the problem: scattered cron jobs, `sleep()` calls and ad-hoc scripts fail silently, can't be monitored and don't survive restarts, so non-trivial systems eventually need a dedicated scheduler that runs work on a schedule or after a delay.

## Key takeaways

- Four core challenges: effectively exactly-once execution (not twice because two scheduler nodes grabbed the job, not zero times because the only node crashed), picking the next due job in milliseconds out of 100M registered jobs, retrying on another worker when one dies mid-job, and observability so failures don't surface days later.
- Functional scope: cron, one-shot and interval schedules; handlers as HTTP endpoints, functions or queue messages; retries with configurable backoff; cancel and pause; status (pending, running, succeeded, failed, retrying); execution history; simple dependencies (B runs after A succeeds).
- Explicitly out of scope: stream processing (Kafka, Flink), full DAG orchestration (Airflow, Temporal) and compute provisioning. A scheduler is one component of those.
- Data model with three tables: `job_definition` (what and when), `job_execution` (one row per run) and `job_lock` (prevents duplicate execution).

## Links

- [Job Scheduler — System Design](https://betterengineers.substack.com/p/job-scheduler-system-design) — The post itself, which has no outbound references. The free part argues for a dedicated distributed scheduler over scattered cron jobs and sleep loops, lists functional and non-functional requirements (exactly-once runs, throughput, recovery, observability) and starts a three-table data model before the paywall.

## Packages and tools

- [cron](https://man7.org/linux/man-pages/man8/cron.8.html) — Unix time-based job runner whose cron expressions the scheduler supports; the post uses scattered cron jobs as the problem it replaces. · area: devops-infra
- [Apache Kafka](https://kafka.apache.org/) — Distributed event log, listed as out of scope for this design. · area: messaging-queues
- [Apache Flink](https://flink.apache.org/) — Stream processing engine, listed as out of scope. · area: messaging-queues
- [Apache Airflow](https://airflow.apache.org/) — DAG-based workflow orchestrator, listed as out of scope since the design targets single jobs rather than pipelines. · area: devops-infra
- [Temporal](https://temporal.io/) — Durable workflow execution platform, listed as out of scope. · area: devops-infra

## Worth learning next

- Claiming due jobs safely in Postgres with `SELECT ... FOR UPDATE SKIP LOCKED` and leases with fencing tokens.
- How BullMQ, Temporal or Kubernetes CronJobs handle missed runs, retries and concurrency policy.

## Source

- Issue on the web: https://betterengineers.substack.com/p/job-scheduler-system-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a264d85428c3064)
