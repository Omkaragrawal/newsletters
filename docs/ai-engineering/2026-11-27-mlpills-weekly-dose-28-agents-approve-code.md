---
title: "Weekly Dose #28 - AI Agents Can Now Approve Code, but Who's Checking Their Work?"
source: "Machine Learning Pills"
date: 2026-11-27
topic: ai-engineering
tags: [coding-agents, llm-routing, supply-chain-security, document-parsing, ai-news]
link: "https://mlpills.substack.com/p/weekly-dose-28-ai-agents-can-now"
---

## Summary

A weekly roundup of five AI developments for builders: an Anthropic product that lets agents review, fix and approve pull requests under repository-defined policies; Z.ai's GLM-5.4 coding model with a loop-transformer architecture; AWS Strands Decider v2, small open-weight models for calibrated classification and routing inside agents; a 1Password backend incident that started from a compromised developer GitHub account; and NVIDIA's open document-parsing datasets and faster Nemotron Parse. The common thread is that reliability now depends on what surrounds the model: verification, calibration, secure pipelines and clean data.

## Key takeaways

- Agent PR tooling splits roles: one agent fixes failing CI and conflicts but cannot merge; approval is governed by a policy file and should start in observation mode before it gets real authority.
- As generation gets cheap, the bottleneck moves to verification and approval; avoid letting generative models be the only check on other generative models.
- Many agent steps are really classification or routing; a calibrated decision model routing between a small and a large LLM reportedly kept 94% of the large model's success at 44% of the cost (workload-specific).
- Track calibration (expected calibration error) and set confidence thresholds for escalation to a stronger model or a human.
- Supply-chain lesson: a single compromised developer identity reached private repos, backend code and CI/CD credentials. Use short-lived scoped credentials, strong auth, and make sure repo access alone can't push to production.
- Many RAG failures start at document parsing (tables, charts, layout); benchmark extraction quality before upgrading the LLM.

## Worth learning next

- Model routing with confidence thresholds in a Node.js LLM gateway (cheap model first, escalate on low confidence).
- Hardening GitHub Actions and CI/CD secrets: OIDC to AWS, environment protection rules, least-privilege tokens.
