---
title: "EP211: How the JVM Works"
source: "ByteByteGo"
date: 2026-04-18
topic: backend-apis
tags: [jvm, java, garbage-collection, load-balancing, locking, mcp]
link: "https://blog.bytebytego.com/p/ep211-how-the-jvm-works"
gmail_thread: "19da13b9cbdc45d2"
---

## Summary

ByteByteGo's weekly refresher walks through the JVM's life cycle from javac to JIT-compiled native code, then covers how Figma's MCP server powers design-to-code and code-to-design, twelve influential AI papers, the request path inside a load balancer, and optimistic versus pessimistic locking. It also links a video on data lakehouses and a survey for a planned "AI for Engineering Leaders" course.

## Key takeaways

- JVM flow: javac emits bytecode; class loaders load classes lazily with parent delegation (Bootstrap, Platform, System); linking verifies bytecode, prepares statics with defaults and resolves symbolic references; initialisation runs static blocks once on first use; then the interpreter runs code and the JIT compiles hot methods into the code cache, giving fast startup plus peak performance later (the same interpreter-plus-JIT idea V8 uses for Node.js).
- JVM memory: heap and method area are shared across threads; each thread gets its own stack, PC register and native method stack; the GC reclaims heap only.
- Use optimistic locking (a version column checked on write, rejected if it changed) for read-heavy data with rare conflicts; use pessimistic row locks when concurrent writes are frequent and a conflict is costly.
- A load balancer's request path: listener on a port and protocol, parse headers, consult health checks, reuse an existing mapping from the connection table, pick a healthy target by rule, rewrite addresses, complete the TCP handshake, terminate or pass through TLS, forward, then optionally rewrite response headers.
- Figma design-to-code: the agent lists the MCP server's tools, calls get_design_context with the file key and node ID from the URL, and generates code from the structured layout and styles; code-to-design injects a capture script into the running UI and maps the chosen DOM to editable Figma frames, auto-layout and text layers.

## Links

- [Figma Design to Code, Code to Design: Clearly Explained](https://blog.bytebytego.com/p/figma-design-to-code-code-to-design) — ByteByteGo's deep dive, written with the Figma team, on why naive screenshot or raw-file approaches fail, how the MCP server's structured context fixes design-to-code, how code-to-design captures DOM into native layers, and the open engineering challenges. (not read: fetch limit)
- What is a Data Lakehouse? (YouTube video) — ByteByteGo's explainer video on combining data-lake storage with warehouse-style tables and queries. (not read: link not resolved)
- AI for Engineering Leaders: course direction survey — A short survey for EMs and tech leads on evaluating engineers when AI writes most code and which metrics still matter. (not read: link not resolved)

## Packages and tools

- [Figma MCP server](https://www.figma.com/blog/the-tldr-on-mcp/) — Figma's MCP server exposing tools such as get_design_context, get_metadata and generate_figma_design for coding agents. · area: ai-llm

## Worth learning next

- Add a version column and conditional UPDATE (`WHERE id = ? AND version = ?`) to a high-read table in a Node.js service, and handle the zero-rows-updated case with a retry or a 409.
- Compare the JVM's tiered JIT with V8's Ignition/TurboFan pipeline to understand warm-up effects in Node.js benchmarks.
- Read the 12 papers list as a study path: Transformer, scaling laws, InstructGPT (RLHF), chain-of-thought and RAG matter most for LLM work.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep211-how-the-jvm-works
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da13b9cbdc45d2)
