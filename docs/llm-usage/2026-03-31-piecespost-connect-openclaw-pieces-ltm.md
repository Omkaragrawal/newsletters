---
title: "How to Connect OpenClaw to Pieces LTM (In 3 Minutes)"
source: "The Pieces Post"
date: 2026-03-31
topic: llm-usage
tags: [agent-memory, mcp, ai-agents, context-engineering]
link: "https://thepiecespost.beehiiv.com/p/how-to-connect-pieces-to-your-ai-agents"
gmail_thread: "19d4470b9da11a51"
---

## Summary

A short vendor tutorial on giving the OpenClaw agent long-term memory by connecting it to Pieces' Long-Term Memory over MCP. Pieces records what you work on into structured memory; once OpenClaw can reach it, the agent starts each session already knowing your projects, past decisions and history, and can write new memories back. The setup is five steps: enable LTM in the Pieces desktop app, expose its local MCP port with an ngrok tunnel, install OpenClaw, install the Pieces MCP skill from ClawHub, and ask the agent to configure itself with the tunnel URL. The mail also carries a Pieces Pro discount.

## Key takeaways

- Persistent agent memory can live outside the agent: a local memory service exposed over MCP lets any MCP-capable agent recall prior work instead of being re-briefed every session.
- The setup tunnels Pieces' local port 39300 to a public ngrok URL so the agent can reach it; that also exposes your work history to anything holding the URL, so treat the tunnel as a secret and close it when done.
- Two-way memory matters: the agent can both read context ("Who am I and what am I working on?") and create memories from its own actions, visible later in the Pieces app.
- A suggested pattern is a recurring job that reads memory every few hours and proposes tasks, turning memory into a proactive work queue.

## Links

- [How to set up OpenClaw with your Pieces Long-Term Memory](https://pieces.app/blog/how-to-set-up-openclaw-with-your-pieces-long-term-memory) — The full written guide behind the mail's steps. (not read: fetch limit)
- [Video: How to Set Up OpenClaw with Pieces Long-Term Memory (Full Guide)](https://www.youtube.com/watch?v=Bh_y65oGzMg) — Walkthrough video of the same setup. (not read: failed)

## Packages and tools

- [Pieces](https://pieces.app/) — Desktop app that captures your work into long-term memory and serves it to AI tools over MCP. · area: ai-llm
- [OpenClaw](https://openclaw.ai/) — Open-source personal agent with a skills marketplace; started with `openclaw init` and `openclaw start --web`. · area: ai-llm
- [Pieces Long-Term Memory MCP skill](https://clawhub.ai/jackrosspieces/pieces-mcp) — ClawHub skill that connects OpenClaw to Pieces LTM. · area: ai-llm
- [ngrok](https://ngrok.com/) — Tunnel that exposes a local port (`ngrok http 39300`) at a public URL. · area: devops-infra

## Worth learning next

- MCP server security: authentication and exposure risks when tunnelling local MCP servers.
- Agent memory design (what to store, how to retrieve, how to forget) for agents you build in Node.js.

## Source

- Issue on the web: https://thepiecespost.beehiiv.com/p/how-to-connect-pieces-to-your-ai-agents
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4470b9da11a51)
