---
title: "Weekly Dose #28 - AI Agents Can Now Approve Code, but Who's Checking Their Work?"
source: "Machine Learning Pills"
date: 2026-11-27
topic: ai-engineering
tags: [coding-agents, llm-routing, supply-chain-security, document-parsing, ai-news]
link: "https://mlpills.substack.com/p/weekly-dose-28-ai-agents-can-now"
gmail_thread: "1a21df32fed01869"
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

## Links

### This week's news
- [Claude Ship beta announcement](https://x.com/ClaudeDevs/status/2124959436640858475) — Anthropic's post on Claude Ship, which the issue describes as Code Review (generally available) plus PR Steward and Claude Approvals (beta) for Team and Enterprise customers on GitHub, billed by token use. (not read: failed)
- [GLM-5.4 launch](https://x.com/ZixuanLi_/status/2124719275864670681) — Post announcing Z.ai's loop-transformer coding and agent model for GLM Coding Plan users with 50 percent more weekly quota than GLM-5.3; the API and open weights were not yet available. (not read: failed)
- [Strands Decider v2 release](https://x.com/MarcJBrooker/status/2124956523113927051) — Post on AWS's five Apache 2.0 open-weight decision models built on Gemma 4 for classification, routing and scoring, with lower calibration error than the first version. (not read: failed)
- [1Password incident update](https://x.com/1Password/status/2125642686443258030) — 1Password's update on an attacker who used an employee's GitHub account to push code into backend services and reach CI/CD credentials; it says vault contents and keys were not exposed. (not read: failed)
- [Nemotron 3.5 Parse datasets](https://x.com/HuggingPapers/status/2125809959204016411) — Post pointing to NVIDIA's open chart, table and multilingual OCR datasets (about 18.9 million examples) and the updated parser with DFlash2 speculative decoding. (not read: failed)

## Packages and tools

- [Claude Ship](https://x.com/ClaudeDevs/status/2124959436640858475) — New Anthropic system (beta) that reviews, fixes and approves pull requests under a repository policy, invoked with /ship in Claude Code · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's terminal coding agent, the entry point for the Claude Ship workflow · area: ai-llm
- [GLM-5.4](https://z.ai/) — Z.ai's new coding and agent model with a loop transformer architecture, available in the GLM Coding Plan, ZCode and Z.ai Chat · area: ai-llm
- [Strands Agents](https://strandsagents.com/) — AWS's open-source agent framework and team; its Decider v2 release adds five open-weight decision models (E2B to 31B) under Apache 2.0 · area: ai-llm
- [Gemma 4](https://ai.google.dev/gemma) — Google's open model family used as the base for the Strands Decider v2 models · area: ai-llm
- [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) — AWS agent infrastructure that has taken the decision-model techniques into its evaluation workflows · area: devops-infra
- [Nemotron 3.5 Parse](https://huggingface.co/nvidia) — NVIDIA's document-to-structured-data model, updated with new training data and DFlash2 speculative decoding for higher throughput · area: ai-llm
- [FreeCAD](https://www.freecad.org/) — Open-source CAD software that Z.ai used in its GLM-5.4 demos · area: utilities

## Worth learning next

- Model routing with confidence thresholds in a Node.js LLM gateway (cheap model first, escalate on low confidence).
- Hardening GitHub Actions and CI/CD secrets: OIDC to AWS, environment protection rules, least-privilege tokens.

## Source

- Issue on the web: https://mlpills.substack.com/p/weekly-dose-28-ai-agents-can-now
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21df32fed01869)
