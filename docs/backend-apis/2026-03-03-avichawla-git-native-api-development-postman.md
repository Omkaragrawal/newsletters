---
title: "Git-Native API Development using New Postman!"
source: "Daily Dose of Data Science"
date: 2026-03-03
topic: backend-apis
tags: [postman, api-testing, git, ci-cd, openapi]
link: "https://blog.dailydoseofds.com/p/git-native-api-development-using"
gmail_thread: "19cb0386bdcb418a"
---

## Summary

A walkthrough, written with Postman, of the "New Postman" (v12) release, which moves API work into the same Git workflow as code. Specs, collections, environments, mocks and tests now live as files in a `.postman` folder in the repo, a new YAML-based v3 collection format replaces JSON, the same collections run locally, in pre-commit hooks and in CI through the Postman CLI, and Agent Mode can coordinate changes across specs, collections, backend code and docs. It also covers the IDE-style UI and bring-your-own-model support with MCP servers.

## Key takeaways

- Keeping API artifacts in the repo means collection changes are reviewed in the same PR as the code change that caused them, ending the export, commit and re-import loop that breaks as teams grow.
- The v3 collection format is YAML, which gives readable PR diffs (no deeply nested JSON) and is easier for LLMs to edit; one collection can now hold REST, GraphQL, gRPC and WebSocket requests.
- One test suite through the whole pipeline: run collections in a pre-commit hook, run the same ones in GitHub Actions via the Postman CLI, and after CI passes `postman workspace push` syncs the validated version to Postman Cloud for consumers.
- Work in two views: local (filesystem, the builder's view) and cloud (published for API consumers); develop locally and let CI handle syncing.
- Agent Mode can scan a codebase (Flask, Express, Kafka endpoints) to generate collections, or upgrade a v1 OpenAPI spec to v2 with a breaking-change analysis, migration guide, new collection and updated backend routes, all as reviewable files; it can use Claude, GPT or a self-hosted model.
- Postman now recommends one workspace per API or service rather than bundling unrelated APIs.

## Packages and tools

- [Postman](https://www.postman.com) — API client and platform; v12 stores collections, specs and tests as files in Git, adds a YAML v3 collection format, Agent Mode and MCP support · area: testing
- [Postman CLI](https://learning.postman.com/docs/postman-cli/postman-cli-overview/) — Runs Postman collections in pre-commit hooks and CI, and pushes validated workspaces to the cloud · area: cli-terminal
- [GitHub Actions](https://github.com/features/actions) — CI service used in the example pipeline to run collection tests · area: devops-infra

## Worth learning next

- Contract testing for Node.js APIs in CI: run collection or OpenAPI-based tests on every PR.
- API versioning and breaking-change detection when moving an OpenAPI spec from v1 to v2.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/git-native-api-development-using
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cb0386bdcb418a)
