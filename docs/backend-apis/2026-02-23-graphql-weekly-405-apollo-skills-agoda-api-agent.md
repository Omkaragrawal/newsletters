---
title: "GraphQL Weekly - Issue 405"
source: "GraphQL Weekly"
date: 2026-02-23
topic: backend-apis
tags: [graphql, mcp, agent-skills, api-security, duckdb]
link: "https://www.graphqlweekly.com/issues/405"
gmail_thread: "19c86b9e85d88a7c"
---

## Summary

This GraphQL Weekly issue is mostly about GraphQL meeting AI agents. Apollo released open-source Agent Skills that teach coding agents its client, server and schema conventions, and Agoda described an MCP server that exposes any internal REST or GraphQL API to agents with no code. It also covers a schema-leak pitfall when introspection is off, a script for collecting GitHub reactions through the GraphQL API, Biome adding GraphQL linting, a first R GraphQL release and a gqlgen tutorial in Go.

## Key takeaways

- Turning introspection off doesn't hide your schema: field-suggestion error messages ("did you mean ...") still leak type and field names, so strip suggestions in your error formatter in production.
- Agoda's API Agent loads full API responses into in-process DuckDB and lets the model run SQL over them, so only a small result reaches the context window and no generated code runs; it is read-only unless a mutation is explicitly whitelisted.
- One MCP deployment can front many internal APIs, each showing up as its own MCP server, by configuring only a target URL and API type.
- Apollo Skills (`npx skills add apollographql/skills`) give agents such as Claude Code, Cursor and Copilot skills for Apollo Client, Server, Connectors, MCP Server, Rover, schema design and operations.
- GitHub's GraphQL API caps queries at 100 results (more triggers EXCESSIVE_PAGINATION) and search returns only recent items, which limits full-history scripts.

## Links

### Articles

- [Get all the reactions to your GitHub content using GraphQL](https://shkspr.mobi/blog/2026/02/get-all-the-reactions-to-your-github-content-using-graphql/) — Terence Eden queries the GitHub GraphQL API through the gh CLI to find reactions on his issues and PRs, noting the 100-result cap, recent-only search and deeply nested JSON output.
- [Apollo Skills: Teaching AI Agents How to Use Apollo and GraphQL](https://www.apollographql.com/blog/apollo-skills-teaching-ai-agents-how-to-use-apollo-and-graphql) — Open-source skill pack with product skills (Client, Server, Connectors, MCP Server, Rover), convention skills (schema design, operations, Rust) and a skill-creator meta skill, installed with `npx skills add`.
- [Agoda's API Agent Converts Any API to MCP with Zero Code and Deployments](https://www.infoq.com/news/2026/02/agoda-api-agent/) — InfoQ on Agoda's single MCP server that connects to internal REST or GraphQL APIs, post-processes responses with DuckDB SQL and blocks mutations by default.
- [GraphQL introspection bypass via field suggestions](https://x.com/0xacb/status/2022643073855951103) — Security tip that schema details leak through suggestion errors even with introspection disabled. (not read: failed)

### Tools and open source

- [Biome v2.4 adds GraphQL linting and formatting in JavaScript](https://x.com/biomejs/status/2023083198993904098) — Release adding embedded GraphQL and CSS linting, framework improvements, inline editor config and a rule profiler. (not read: failed)
- [gqlr v0.1.0 is now on CRAN](https://bsky.app/profile/schloerke.com/post/3mcastbdcck24) — First CRAN release of an R GraphQL implementation, with GraphiQL support and better errors and mutation validation. (not read: failed)

### Videos

- [You Don't Have to Like It, But You Should Know It (Golang)](https://www.youtube.com/watch?v=cTKX3Nttq28) — HuseyinCodes builds a book-library GraphQL API in Go with gqlgen, covering queries, mutations and subscriptions. (not read: failed)

## Packages and tools

- [Apollo Skills](https://github.com/apollographql/skills) — Agent Skills teaching AI coding agents Apollo and GraphQL best practices. · area: ai-llm
- [DuckDB](https://github.com/duckdb/duckdb) — In-process analytical SQL engine, used to post-process API responses for agents. · area: databases-orms
- [@biomejs/biome](https://www.npmjs.com/package/@biomejs/biome) — Linter and formatter; v2.4 adds embedded GraphQL and CSS linting. · area: build-tooling
- [gqlr](https://github.com/schloerke/gqlr) — GraphQL server implementation for R; v0.1.0 released on CRAN. · area: http-networking
- [gqlgen](https://github.com/99designs/gqlgen) — Schema-first GraphQL server library for Go. · area: http-networking
- [GitHub CLI](https://github.com/cli/cli) — gh command, used to run GraphQL queries against GitHub. · area: cli-terminal

## Worth learning next

- Hardening a Node.js GraphQL server: disable suggestions and introspection in production, depth and cost limits, persisted queries.
- Exposing an internal API to agents through MCP with read-only defaults and SQL post-processing.

## Source

- Issue on the web: https://www.graphqlweekly.com/issues/405
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c86b9e85d88a7c)
