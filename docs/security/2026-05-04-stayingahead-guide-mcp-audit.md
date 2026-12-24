---
title: "[GUIDE] MCP Audit"
source: "Staying Ahead"
date: 2026-05-04
topic: security
tags: [mcp, supply-chain-security, npm-security, prompt-injection, agent-security]
link: "https://newsletter.stayingahead.com/p/guide-mcp-audit"
gmail_thread: "19df31123c802d33"
---

## Summary

Vaibhav Sisinty walks through the eight checks he runs before adding any MCP server to a coding agent, using the Brave Search MCP server as the worked example. The motivation: MCP servers run as local processes with your full user permissions (SSH keys, shell, internal network), the protocol sandboxes none of it, researchers have filed 30+ CVEs against MCP servers, mcp-remote shipped a CVSS 9.6 RCE to 437,000 downloads, and OX Security found about 200,000 servers exposed over STDIO with no input sanitisation. The checklist covers publisher verification, reading the source, npm audit, tool-description injection, transport binding, mcp-scan, version pinning and a sandboxed first run.

## Key takeaways

- Treat `claude mcp add` like installing an unknown npm package with shell access: verify the npm scope and GitHub org match the vendor and that the vendor's docs link back to the repo (typosquatting is how the Postmark attack worked).
- Read the source (most servers are 200-500 lines): a search server should only make outbound HTTP to its API; `child_process.exec`, writes outside its own directory or any `postinstall` script need a full read.
- Tool descriptions are instructions the model follows, so inspect them for cross-tool references, file-access asks, encoded or overly long text; Cursor's MCPoison (CVE-2025-54136) worked through a poisoned description.
- HTTP/SSE servers must bind to 127.0.0.1, never 0.0.0.0, which exposes them to the network and to DNS rebinding from the browser.
- Use mcp-scan's tool pinning: it hashes each tool description on first scan and alerts if it changes later, catching the "clean on day 1, malicious on day 7" rug pull. Pin exact versions and re-audit before upgrading.
- Do the first run in a container with `--network none`; if the server breaks because it can't reach an unexpected endpoint, that is a finding.
- Triage npm audit results by where they sit: a moderate issue in a transitive dev dependency is noted; a high or critical one in a runtime dependency that handles input blocks adoption.

## Links

- [The mother of all AI supply chains (OX Security)](https://www.ox.security/blog/the-mother-of-all-ai-supply-chains-critical-systemic-vulnerability-at-the-core-of-the-mcp/) — OX's research on a systemic weakness in how MCP's STDIO transport launches servers, with the count of exposed servers and registries that accepted an unreviewed proof-of-concept package (nine of eleven). (not read: fetch limit)
- [Security best practices (Model Context Protocol docs)](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices) — The official MCP guidance on threats like confused deputy, token passthrough, session hijacking and local server compromise, with mitigations. (not read: fetch limit)

## Packages and tools

- [mcp-scan](https://github.com/invariantlabs-ai/mcp-scan) — Scans configured MCP servers for prompt injection and tool poisoning and pins tool-description hashes to detect rug pulls. · area: security
- [mcp-remote](https://www.npmjs.com/package/mcp-remote) — Proxy that connects local MCP clients to remote servers; had a CVSS 9.6 RCE flaw. · area: ai-llm
- [Brave Search MCP server](https://github.com/brave/brave-search-mcp-server) — Brave's official MCP server for web search, used as the audit example. · area: ai-llm
- [npm audit](https://docs.npmjs.com/cli/commands/npm-audit) — Reports known vulnerabilities in a package's dependency tree. · area: security
- [Snyk agent-scan](https://github.com/snyk/agent-scan) — Scanner for agent and MCP setups that asks for consent before starting each STDIO server. · area: security

## Worth learning next

- Running MCP servers in Docker with no network and a read-only filesystem by default, then allowlisting only the hosts they need.
- npm supply-chain hygiene for Node teams: lockfiles, `--ignore-scripts`, provenance and scope checks.

## Source

- Issue on the web: https://newsletter.stayingahead.com/p/guide-mcp-audit
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19df31123c802d33)
