---
title: "Job Scheduler — System Design"
source: "Better Engineering from Better Engineers"
date: 2026-12-11
topic: system-design
tags: [job-scheduler, cron, exactly-once, distributed-locks, retries]
link: "https://betterengineers.substack.com/p/job-scheduler-system-design"
---

## Summary

The first part of a design for a distributed job scheduler (the email stops at the data model). It frames the problem: scattered cron jobs, `sleep()` calls and ad-hoc scripts fail silently, can't be monitored and don't survive restarts, so non-trivial systems eventually need a dedicated scheduler that runs work on a schedule or after a delay.

## Key takeaways

- Four core challenges: effectively exactly-once execution (not twice because two scheduler nodes grabbed the job, not zero times because the only node crashed), picking the next due job in milliseconds out of 100M registered jobs, retrying on another worker when one dies mid-job, and observability so failures don't surface days later.
- Functional scope: cron, one-shot and interval schedules; handlers as HTTP endpoints, functions or queue messages; retries with configurable backoff; cancel and pause; status (pending, running, succeeded, failed, retrying); execution history; simple dependencies (B runs after A succeeds).
- Explicitly out of scope: stream processing (Kafka, Flink), full DAG orchestration (Airflow, Temporal) and compute provisioning. A scheduler is one component of those.
- Data model with three tables: `job_definition` (what and when), `job_execution` (one row per run) and `job_lock` (prevents duplicate execution).

## Worth learning next

- Claiming due jobs safely in Postgres with `SELECT ... FOR UPDATE SKIP LOCKED` and leases with fencing tokens.
- How BullMQ, Temporal or Kubernetes CronJobs handle missed runs, retries and concurrency policy.
