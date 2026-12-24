---
title: "Figma Design to Code, Code to Design: Clearly Explained"
source: "ByteByteGo"
date: 2026-04-14
topic: ai-engineering
tags: [mcp, context-engineering, coding-agents, frontend, design-systems]
link: "https://blog.bytebytego.com/p/figma-design-to-code-code-to-design"
gmail_thread: "19d8ca32f32deb80"
---

## Summary

Based on interviews with the Figma team, this deep dive explains how Figma's MCP server turns designs into code and live UIs back into designs. It starts with why screenshots (no exact values) and the raw REST API JSON (far too much noise for a context window) both fail, then walks through the four steps of design-to-code and the DOM-capture path of code-to-design. It ends with the engineering problems that remain: token budgets, mapping design components to code components, information lost on each round trip, and serving many agents with different abilities.

## Key takeaways

- The value of an MCP server is in the transformation, not the protocol: Figma's server turns raw design JSON into what a developer thinks in, so pixel positions become layout relationships ("centred in parent"), hex values become design-token names, deep layer trees are flattened, and components carry links to their code files.
- Respect tool-response budgets with a scan-then-zoom pattern: Claude Code caps MCP tool responses at about 25,000 tokens by default, so `get_metadata` returns a sparse XML outline of a page and `get_design_context` is then called only on the nodes you need. The same pattern fits any MCP server over a codebase or document store.
- Code Connect maps Figma node IDs to files like `src/components/ui/Button.tsx`, so the agent reuses existing components instead of creating near-duplicates; without it, generated code drifts from the design system, and the mappings still need upkeep (`get_code_connect_suggestions` proposes them).
- Code-to-design (`generate_figma_design`) does not screenshot: an injected script walks the live DOM for computed styles, text and hierarchy, and the backend rebuilds native layers, turning flexbox and grid into auto-layout, so the result stays editable.
- Each round trip is lossy: design context carries no state, handlers or API calls, and the DOM capture drops them again, so the agent has to re-infer the non-visual logic every time.
- The server's output defaults to a React + Tailwind framing but is a structured description, not code; the agent writes the code in whatever framework you ask for.

## Links

- [Figma MCP server documentation](https://developers.figma.com/docs/figma-mcp-server/) — Figma's developer docs for the MCP server that the article dissects. (not read: fetch limit)
- [Figma MCP server tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts) — Reference for the tools named in the article, such as `get_design_context`, `get_metadata`, `get_screenshot` and `generate_figma_design`. (not read: fetch limit)
- [Better code, fewer tokens: the benefits of Code Connect in MCP](https://www.figma.com/blog/the-benefits-of-code-connect-in-mcp/) — Figma's post on how component-to-code mappings cut tokens and improve reuse in generated code. (not read: fetch limit)

## Packages and tools

- [Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/) — Remote MCP server (Streamable HTTP) that gives coding agents structured design context and lets them write to the canvas. · area: ai-llm
- [Code Connect](https://github.com/figma/code-connect) — Maps Figma components to code components so agents reuse them. · area: frontend-ui
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation used to open staging or production URLs and inject Figma's capture script. · area: testing
- [Tailwind CSS](https://www.npmjs.com/package/tailwindcss) — Utility CSS framework that the design context is framed around by default. · area: frontend-ui
- [Claude Code](https://github.com/anthropics/claude-code) — Coding agent that consumes the Figma MCP server. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, also supported for design-to-code and code-to-design. · area: ai-llm

## Worth learning next

- Designing your own MCP server in Node.js for a large domain (a service catalogue or log store): what to include, how to shape output for LLMs, and a scan-then-zoom tool pair to stay under response limits.
- MCP's Streamable HTTP transport and how auth is handled for remote servers.

## Source

- Issue on the web: https://blog.bytebytego.com/p/figma-design-to-code-code-to-design
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d8ca32f32deb80)
