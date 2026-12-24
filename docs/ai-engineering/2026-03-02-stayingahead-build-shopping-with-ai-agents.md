---
title: "[BUILD] shopping with ai agents"
source: "Staying Ahead"
date: 2026-03-02
topic: ai-engineering
tags: [webmcp, mcp, agentic-commerce, ucp, ai-agents]
link: "https://www.stayingahead.com/p/build-shopping-with-ai-agents"
gmail_thread: "19cae65d891e9845"
---

## Summary

A hands-on build that wires three layers together on a concert-ticket booking page so AI agents can find, interact with and buy from it: schema.org markup for on-page discovery, Google's WebMCP early preview (in Chrome 146 Canary) to expose the page's actions as browser-side tools, and the Universal Commerce Protocol (UCP) for checkout. It follows an earlier post that built a UCP-compliant record store, and explains why WebMCP is not the same as wrapping your API in an MCP server. The local setup uses Google's UCP Python reference server and a small Express backend for concert availability and seat holds.

## Key takeaways

- WebMCP runs inside the user's browser session with their existing auth, cookies and context, while classic MCP is backend to backend; they are different entry points for different kinds of agents, so you may need both.
- Forms can become agent tools with a few attributes, and anything else is registered with `navigator.modelContext.registerTool()`; checking `e.agentInvoked` lets one handler serve both humans and agents without separate endpoints.
- Model scarce resources explicitly: `holdSeats` locks seats for 10 minutes while the agent checks out, and an expired hold makes UCP reject the transaction so the agent must start again, one failure mode handled across both protocols.
- Keep the merchant as the price authority: UCP validates price server-side, so an agent that hallucinates or tampers with a price (₹100000 vs ₹1500) is rejected; discount `allocations` map every discounted rupee to a line item.
- WebMCP covers only MCP's tools (no prompts or resources), the spec is still in W3C incubation and will change, and keeping the visible UI in sync with agent actions is your job.
- There is still no discovery layer for agents (no WebMCP sitemap or registry); agents find your tools only after landing on the page, which leaves Google's search and Gemini as the gatekeeper.

## Links

- [Build AI commerce developer tools (UCP record store)](https://www.stayingahead.com/p/build-ai-commerce-developer-tools) — The earlier Staying Ahead build of a UCP-compliant store where agents discover products, create checkout sessions, apply discounts and pay through a standard API. (not read: fetch limit)
- [Chrome Canary](https://google.com/chrome/canary) — The developer channel of Chrome needed to try WebMCP, enabled via the "WebMCP for testing" flag in `chrome://flags`. (not read: fetch limit)
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) — The tool the post suggests for listing a page's registered tools, calling them by hand and debugging responses without a connected agent. (not read: fetch limit)

## Packages and tools

- [WebMCP](https://github.com/webmachinelearning/webmcp) — Proposed browser API (`navigator.modelContext`) that lets pages register tools for in-browser AI agents; early preview in Chrome 146 Canary · area: ai-llm
- [uv](https://github.com/astral-sh/uv) — Fast Python package and project manager used to run the UCP sample server · area: build-tooling
- [express](https://www.npmjs.com/package/express) — Node.js web framework used for the mock concert backend · area: web-frameworks
- [Compresr](https://compresr.ai/) — Context-compression API for LLM pipelines and agents, claiming large token savings · area: ai-llm
- [Castari](https://www.castari.com/) — One-command deployment of Claude Agent SDK agents into sandboxed, auto-scaling environments with observability · area: devops-infra
- [Canary](https://www.runcanary.ai/) — AI QA agent that reads a PR diff and runs end-to-end tests on real user flows · area: testing

## Worth learning next

- Expose one Node.js endpoint both as an MCP server tool and as a WebMCP tool, and compare auth handling.
- Reservation and hold patterns (TTL locks, idempotent checkout) for inventory that agents and humans compete for.
- Server-side price and entitlement checks for any API that LLM agents call.

## Source

- Issue on the web: https://www.stayingahead.com/p/build-shopping-with-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cae65d891e9845)
