---
title: "How I Build AWS Architecture Diagrams with Claude Code and My Custom Skill"
source: "The AI Cloud Engineers"
date: 2026-12-02
topic: cloud-aws
tags: [aws, claude-code, agent-skills, architecture-docs]
link: "https://blog.thecloudengineers.com/p/how-i-build-aws-architecture-diagrams"
gmail_thread: "1a2364e9f819a95d"
---

## Summary

A workflow for using Claude Code to design, draw and review AWS architectures. The system is described to Claude Code with AWS-specific tooling, an editable draw.io diagram is generated with the author's custom skill, and the result is checked with a Well-Architected review skill. Only the introduction and workflow outline are public; the prompts, the worked example and the review findings are paid.

## Key takeaways

- Give the agent domain tools and guidance rather than asking it to "draw something that looks like AWS": the aim is a structured design that is then visualised and reviewed.
- Pipeline: requirements → architecture design (Agent Toolkit for AWS) → editable draw.io diagram (custom skill) → Well-Architected review → improvements.
- Output an editable format (draw.io) instead of an image, so the diagram can be corrected and kept in sync with the design.
- Close the loop with a best-practice review step, so the diagram is checked, not just produced.
- Example prompts, architecture and findings: not available (paywall).

## Links

- [How I Build AWS Architecture Diagrams with Claude Code and My Custom Skill](https://blog.thecloudengineers.com/p/how-i-build-aws-architecture-diagrams) — The post; only the intro and the three-step workflow are public (not read: paywall for the rest).

## Packages and tools

- [Claude Code](https://www.anthropic.com/claude-code) — Anthropic's terminal coding agent, driving the workflow with skills · area: ai-llm
- [draw.io](https://www.drawio.com/) — Diagram editor whose XML format the custom skill generates · area: utilities
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/) — AWS best-practice pillars used as the review checklist · area: devops-infra

## Worth learning next

- Writing a Claude Code skill that emits a structured artifact (diagram, IaC) plus a validation step.
- The six Well-Architected pillars as a review checklist for backend designs.

## Source

- Issue on the web: https://blog.thecloudengineers.com/p/how-i-build-aws-architecture-diagrams
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2364e9f819a95d)
