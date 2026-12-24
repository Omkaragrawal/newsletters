---
title: "GraphQL Weekly - Issue 403"
source: "GraphQL Weekly"
date: 2026-02-10
topic: backend-apis
tags: [graphql, api-security, agent-skills, mcp, supabase]
link: "https://www.graphqlweekly.com/issues/403"
gmail_thread: "19c43c785cf3e068"
---

## Summary

A short issue (dated Feb 8) with five items: The Guild's Hive replaces its GraphQL Playground with a new Laboratory, Apollo publishes skills that teach coding agents to write GraphQL well, PortSwigger adds a GraphQL API security learning path, Wiz explains how it got full access to Moltbook's database, and The Graph adds an MCP agent that turns plain-English requests into GraphQL queries. The security item is the most useful read for backend engineers.

## Key takeaways

- Moltbook breach pattern: a Supabase key shipped in client-side JavaScript plus missing Row Level Security gave anyone full read and write access; PostgREST error messages leaked table names and GraphQL introspection mapped the schema. About 1.5 million agent API tokens, ~35,000 emails and 4,060 private agent conversations were exposed. Never rely on a public anon key without RLS, and turn introspection and verbose errors off in production.
- Apollo Skills install with `npx skills add apollographql/skills` and teach Claude Code, Cursor or Copilot Apollo's conventions (nullability, named operations, error handling) so you stop repeating them every session.
- PortSwigger's new GraphQL path covers endpoint discovery, introspection bypass, unsanitised arguments, brute force via aliasing and CSRF, with defences for each.
- GraphQL tooling is moving towards agents: skills for coding agents and MCP servers that let agents query GraphQL APIs in natural language.

## Links

### Releases

- [Hive introduces the new Laboratory](https://the-guild.dev/graphql/hive/product-updates/2026-01-28-new-laboratory) — Hive swapped its GraphQL Playground for a Laboratory built around code-editor habits, aimed at writing operations, managing execution context and debugging. (not read: fetch limit)
- [Apollo Skills: teaching AI agents how to use Apollo and GraphQL](https://www.apollographql.com/blog/apollo-skills-teaching-ai-agents-how-to-use-apollo-and-graphql) — An open-source set of skills that teaches coding agents (Claude Code, Cursor, Copilot) to write GraphQL and use Apollo tools the recommended way; install with `npx skills add apollographql/skills` and pick the skills and agents to configure.

### Tutorials

- [PortSwigger's new learning path for GraphQL API security](https://x.com/WebSecAcademy/status/2018317253872103474) — Web Security Academy announcement of a GraphQL path covering endpoint discovery, introspection bypass, unsanitised arguments, brute-force and CSRF, with exploitation and mitigation. (not read: failed)

### Articles

- [Hacking Moltbook (Wiz)](https://www.wiz.io/blog/exposed-moltbook-database-reveals-millions-of-api-keys) — A Supabase key hardcoded in client JavaScript and no RLS policies gave unauthenticated read/write access to the AI-agent social site; PostgREST errors and GraphQL introspection revealed the schema. Exposed: 1.5M API tokens, ~35k emails, 4,060 private agent conversations (some holding plaintext third-party keys), ~4.75M records overall, with 1.5M agents owned by only ~17k humans.

### Announcements

- [The Graph launches an MCP agent for natural-language GraphQL queries](https://x.com/graphprotocol/status/2019847506855710962) — An MCP agent converts English requests into GraphQL queries against The Graph Network, with x402 payment support for autonomous agents in progress. (not read: failed)

## Packages and tools

- [GraphQL Hive](https://github.com/graphql-hive/console) — The Guild's GraphQL schema registry and observability platform, now with the Laboratory query editor · area: observability
- [Apollo Skills](https://github.com/apollographql/skills) — Agent skills that teach coding assistants Apollo and GraphQL best practices · area: ai-llm
- [skills](https://www.npmjs.com/package/skills) — CLI used via `npx skills add` to install agent skills into coding assistants · area: cli-terminal
- [Supabase](https://supabase.com) — Postgres backend platform whose public key plus missing RLS caused the Moltbook exposure · area: databases-orms
- [PostgREST](https://github.com/PostgREST/postgrest) — REST API over Postgres used by Supabase; its error messages leaked table names · area: databases-orms

## Worth learning next

- Audit a GraphQL API you run: is introspection off in production, are errors masked, and are query depth, cost and alias limits enforced?
- Work through PortSwigger's GraphQL labs, then check that every Supabase or Postgres table reachable with a public key has RLS policies.

## Source

- Issue on the web: https://www.graphqlweekly.com/issues/403
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c43c785cf3e068)
