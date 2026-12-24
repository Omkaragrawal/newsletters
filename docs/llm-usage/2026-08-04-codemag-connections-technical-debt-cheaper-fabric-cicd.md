---
title: "CODE CONNECTIONS: Technical Debt Just Got Cheaper to Fix"
source: "CODE Magazine"
date: 2026-08-04
topic: llm-usage
tags: [technical-debt, ai-assisted-development, vertical-slices, ci-cd, agent-instructions]
link: ""
gmail_thread: "19fc90045d7873a2"
---

## Summary

CODE Magazine's August 2026 mailing is mostly its calendar: a free webinar by Markus Egger arguing that AI changes the economics of technical debt (clean-ups that used to look too risky or costly are now affordable), a .NET 11 performance webinar and paid classes on Microsoft Fabric, Microsoft Agent Framework and AI-assisted development. The useful part is two blog posts. One shows how to check that a Microsoft Fabric CI/CD deployment actually carried the tables, views and procedures inside each item, using SSMS 22 Schema Compare. The other, part 10 of CODE's AI-assisted greenfield series, builds the ManageDegrees reference-data slice and shows how fixing the agent's instruction files, not the generated code, got a slice through review first time.

## Key takeaways

- When AI-generated code drifts from your architecture (here, layer-based folders instead of vertical slices), delete it and fix the instruction and prompt files, then regenerate; the next slice passed code review on the first try.
- Keep implementation prompts narrow and sequenced: confirm one storage location and one route shape, build the add flow, then a list query with deterministic ordering, then tests and any migration; explicitly exclude neighbouring features.
- Enforce uniqueness twice: an application check for fast feedback plus a database constraint that catches retries, bypasses and bad imports; test success, duplicate and listing paths, and require a migration file for any schema change.
- Fabric deployment pipelines move workspace items, not their contents: a warehouse or lakehouse can arrive in Test without its tables, views or procedures, so add a schema comparison step to every release.
- SSMS 22 Schema Compare (preview) over Fabric SQL endpoints shows the differences and generates a fix-up script; warehouse scripts run directly, lakehouse scripts must be converted to Spark SQL, and metadata still needs a separate check.
- Matching object counts don't prove matching contents, and a schema match says nothing about whether the data is right.

## Links

- [How to Validate Microsoft Fabric CI/CD Deployments Using SQL Server 2025 and SSMS 22](https://codemag.com/Blog/fabric-intelligence/validate-fabric-cicd) — Explains that Fabric pipelines and Git migrations copy items but not the objects stored in them, and walks through SSMS 22 Schema Compare: open Dev and Test via SQL endpoints, compare, generate a script, run it (converting to Spark SQL for lakehouses) and make the step part of each release.
- [AI-Assisted Greenfield Software Development, Part 10: ManageDegrees](https://codemag.com/Blog/AIPractitioner/AIAGSD10) — Builds a canonical degree catalogue with add, list and uniqueness only, enforced in app and database; the author also rewrote the earlier ManageRanks slice after it used layer folders, revising the .github instruction files in response to Copilot PR review comments.

## Packages and tools

- [SQL Server Management Studio 22](https://learn.microsoft.com/en-us/ssms/) — SQL client whose Schema Compare (preview) diffs and scripts schema differences between Fabric environments · area: databases-orms
- [Microsoft Fabric](https://www.microsoft.com/en-us/microsoft-fabric) — Microsoft's data and analytics platform with deployment pipelines for Dev, Test and Prod workspaces · area: devops-infra
- [GitHub Copilot](https://github.com/features/copilot) — Used as the automated pull-request reviewer whose comments drove changes to the instruction files · area: ai-llm
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) — Framework for orchestrating LLM agents, subject of a CODE class · area: ai-llm

## Worth learning next

- Write repo-level instruction files (AGENTS.md or .github/copilot-instructions.md) that pin your Node.js service's folder structure, then test them by regenerating one feature.
- Add a schema-diff check to your own deployment pipeline (for example, compare migration state between staging and production before release).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fc90045d7873a2)
