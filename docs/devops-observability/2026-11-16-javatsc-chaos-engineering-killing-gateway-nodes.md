---
title: "Day 86: Chaos Engineering - Killing Gateway Nodes and Verifying Recovery"
source: "Build Discord With Java"
date: 2026-11-16
topic: devops-observability
tags: [chaos-engineering, resilience, self-healing, testing, sre]
link: "https://javatsc.substack.com/p/day-86-chaos-engineering-killing"
gmail_thread: "1a1e2092fb1e5aca"
---

## Summary

A lesson from a build-a-chat-system series about adding chaos experiments to a gateway cluster. The first naive chaos monkey killed a random live node every few seconds with nothing replacing them, so the cluster simply ran out of nodes and the experiment measured nothing useful. The lesson argues that the real discipline is defining steady state up front and checking it automatically, with healing handled by a separate component. The emailed version stops before the architecture section.

## Key takeaways

- Killing things is the easy half of chaos engineering; the hard half is a concrete, automatically checked definition of "healthy" during the experiment.
- Without automated steady-state checks you need a person watching a dashboard, which does not scale or survive that person being away.
- Killing nodes without any replacement turns the test into slowly deleting the cluster; bound the failure you inject.
- Keep the chaos injector and the healer as separate components with no coordination, mirroring how an autoscaling group replaces instances without knowing why they died.
- Run the experiment for real; this failure mode only showed up in execution, not on a whiteboard.

## Links

- [Day 86: Chaos Engineering - Killing Gateway Nodes and Verifying Recovery](https://javatsc.substack.com/p/day-86-chaos-engineering-killing) — The lesson itself, which has no outbound links: a naive chaos monkey with no healer simply deletes a three-node cluster, so the lesson argues for automated steady-state checks and a separate healing component.

## Packages and tools

- [Chaos Monkey](https://github.com/Netflix/chaosmonkey) — Netflix's tool that randomly terminates instances in production; the lesson uses it as the familiar but incomplete mental model of chaos engineering. · area: devops-infra
- [Amazon EC2 Auto Scaling](https://aws.amazon.com/ec2/autoscaling/) — Replaces terminated instances without knowing why they died, the model for keeping the healer separate from the chaos injector. · area: devops-infra
- [Spring Boot](https://spring.io/projects/spring-boot) — Java application framework the course contrasts against (each lesson opens with a "Spring Boot trap"). · area: web-frameworks

## Worth learning next

- Kubernetes self-healing (ReplicaSets, liveness/readiness probes, PodDisruptionBudgets) as the "healer" side.
- Chaos tooling on Kubernetes and AWS (e.g. Chaos Mesh, AWS Fault Injection Service).
- Defining SLO-based steady-state checks for WebSocket gateways.

## Source

- Issue on the web: https://javatsc.substack.com/p/day-86-chaos-engineering-killing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e2092fb1e5aca)
