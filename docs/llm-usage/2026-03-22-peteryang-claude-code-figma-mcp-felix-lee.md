---
title: "How to Design and Code with Claude Code and Figma MCP in 50 Min | Felix Lee"
source: "Peter Yang (Behind the Craft)"
date: 2026-03-22
topic: llm-usage
tags: [claude-code, mcp, design-engineering, ai-assisted-development]
link: "https://creatoreconomy.so/p/master-claude-code-figma-mcp-for-design-felix-lee"
gmail_thread: "19d15dfeadd67608"
---

## Summary

Podcast episode with Felix Lee, who teaches designers to code with Claude Code and the
Figma MCP server. He demos turning a Figma frame into a working website in about 15
minutes, a FigJam flowchart into a working game, a UX-reviewer skill for design
feedback, and pushing code back into Figma as editable layers to explore variations.
The email carries the chapter list and the first of Peter's ten takeaways (setting up
Figma MCP); the rest is behind the paywall.

## Key takeaways

- Figma MCP setup in Claude Code is three steps: `claude mcp add --transport http figma https://mcp.figma.com/mcp`, run `/mcp` in Claude Code and pick Figma to authenticate in the browser, then paste a frame's "Copy link to selection" URL with "Build this design".
- Linking a specific frame or layer gives the agent structured design data (layout, styles) instead of a screenshot, which is what makes design-to-code faithful.
- The loop runs both ways: code can be exported back into Figma as editable layers, so designers can branch variations from what actually shipped.
- Packaging review criteria as a reusable agent skill (a "UX reviewer") turns design feedback into a repeatable step.
- Felix's view is that designers who can ship working code are among the most valuable hires, and most aren't adapting fast enough.

## Packages and tools

- [Figma MCP server](https://mcp.figma.com/mcp) — Remote MCP endpoint that exposes Figma frames and layers to coding agents, and can write code back as editable layers. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Terminal coding agent used for design-to-code and back. · area: ai-llm
- [Figma](https://www.figma.com/) — Design tool; FigJam flowcharts were also turned into a game. · area: frontend-ui

## Worth learning next

- Adding remote MCP servers (HTTP transport, OAuth) to Claude Code, and writing reusable skills for review steps.
- Design tokens and keeping a component library in sync between Figma and code.

## Source

- Issue on the web: https://creatoreconomy.so/p/master-claude-code-figma-mcp-for-design-felix-lee
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d15dfeadd67608)
