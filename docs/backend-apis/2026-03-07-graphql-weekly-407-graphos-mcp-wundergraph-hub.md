---
title: "GraphQL Weekly - Issue 407"
source: "GraphQL Weekly"
date: 2026-03-07
topic: backend-apis
tags: [graphql, graphql-federation, mcp, api-security, schema-evolution]
link: "https://www.graphqlweekly.com/issues/407"
gmail_thread: "19cc9a5f9bb0421e"
---

## Summary

A short issue: the GraphQLConf 2026 schedule is out (keynotes include Meta engineers on reinventing the technology they created, and Benjie Gillam on a golden path for GraphQL adoption), Claude gains a built-in GraphOS MCP Tools connector for Apollo docs, GraphQL best practices and Apollo Connectors, WunderGraph launches Hub for proposing federated schema changes top-down on a visual canvas, and Intigriti highlights GraphQL Cop for automated GraphQL security checks. A meetup round-up and a social post round it out.

## Key takeaways

- Federated graphs are usually built bottom-up by subgraph teams; WunderGraph Hub flips that so consumers propose changes at the supergraph level, and the tool works out which subgraphs are affected and routes approvals to their owners.
- GraphQL Cop automates the standard GraphQL attack checks (introspection left on, alias overloading, field duplication, other DoS vectors) and prints ready-to-run cURL reproductions, which makes it easy to add to CI.
- Coding agents can now pull Apollo documentation and GraphQL best practices through an MCP connector, including Apollo Connectors for wrapping REST APIs in GraphQL.

## Links

The mail's links are list-manager tracking redirects; the pages below were found by search. Event and meetup links are not listed.

### Community and events

- GraphQLConf 2026 schedule is live — The Menlo Park lineup, with Meta engineers on why they are reinventing the technology they created and Benjie Gillam on a golden path for GraphQL adoption; the mail link is a tracking redirect. (not read: failed)

### Announcements

- [GraphOS MCP Tools connector for Claude](https://claude.com/connectors/graphos-tools) — Listing for Apollo's connector that gives Claude access to Apollo docs, GraphQL best practices and Apollo Connectors for REST-to-GraphQL integrations. (not read: fetch limit)
- [GraphOS MCP Tools docs (Apollo)](https://www.apollographql.com/docs/graphos/platform/graphos-mcp-tools) — Apollo's documentation for setting up and using the GraphOS MCP tools. (not read: fetch limit)
- [WunderGraph Hub](https://wundergraph.com/hub) — WunderGraph's new tool for designing supergraph changes on a visual canvas, finding affected subgraphs and routing approvals across teams. (not read: fetch limit)

### Tools and open source

- [Five easy ways to hack GraphQL targets (Intigriti)](https://www.intigriti.com/researchers/blog/hacking-tools/five-easy-ways-to-hack-graphql-targets) — Intigriti's guide to common GraphQL weaknesses, featuring GraphQL Cop for automating introspection, alias overloading, field duplication and DoS checks with cURL examples. (not read: fetch limit)

## Packages and tools

- [GraphQL Cop](https://github.com/dolevf/graphql-cop) — Python security audit utility that tests a GraphQL endpoint for common misconfigurations and DoS vectors and prints cURL reproductions. · area: security
- [WunderGraph Hub](https://wundergraph.com/hub) — Visual, consumer-first design and approval workflow for GraphQL federation schema changes. · area: http-networking
- [Apollo GraphOS](https://www.apollographql.com/graphos) — Apollo's GraphQL federation platform, now reachable from Claude through an MCP connector. · area: http-networking

## Worth learning next

- Run GraphQL Cop against a staging GraphQL endpoint and add query depth and cost limits for what it finds.
- Schema change governance in federation: who approves a supergraph change and how breaking changes are detected.

## Source

- Issue on the web: https://www.graphqlweekly.com/issues/407
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cc9a5f9bb0421e)
