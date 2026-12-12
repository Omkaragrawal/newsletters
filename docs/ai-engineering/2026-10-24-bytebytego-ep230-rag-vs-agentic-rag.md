---
title: "EP230: RAG vs Agentic RAG"
source: "ByteByteGo"
date: 2026-10-24
topic: ai-engineering
tags: [rag, agentic-rag, oauth, oidc, linux]
link: "https://blog.bytebytego.com/p/ep230-rag-vs-agentic-rag"
gmail_thread: "1a16e8bfd140cecc"
---

## Summary

This weekly refresher has three short explainers plus a video link and two sponsored blocks. Classic RAG retrieves once from a knowledge base, adds the result to the prompt and generates, so answer quality depends on that single retrieval. Agentic RAG lets an agent pick tools (documents, APIs, databases, web), check whether the evidence is sufficient and search again or switch tools until it is. The other explainers separate OAuth 2.0 (authorization) from OIDC (authentication on top of it) and tour the Linux directory layout.

## Key takeaways

- Classic RAG is a fixed pipeline: retrieve, augment the prompt, generate.
- Agentic RAG adds a loop: choose a tool, fetch, judge sufficiency, refine or switch, then generate once evidence is enough.
- OAuth 2.0 lets an app act on your behalf without your password: the authorization server issues a code that the app exchanges for an access token.
- OIDC adds an id_token, a signed JWT that says who signed in; OAuth answers what you may touch, OIDC answers who you are.
- Linux layout: /etc for system config, /var for changing data such as logs, /bin for essential commands, /home per user, /media for temporarily mounted drives (the email's line placing USB mounts in /bin is a mistake).

## Links

- [Top 5 AI Building Blocks Every Engineer Should Know](https://www.youtube.com/watch?v=Dddv7P_k60o) — ByteByteGo's YouTube video that opens this refresher; its page description only promotes the channel and does not list the five building blocks, so the details are in the video itself.

## Worth learning next

- The OAuth 2.0 authorization code flow with PKCE and verifying OIDC id_tokens in a Node.js backend
- Evidence-sufficiency checks and retry limits in agentic RAG loops
- Where container images and Kubernetes pods put logs and config on the Linux filesystem

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep230-rag-vs-agentic-rag
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a16e8bfd140cecc)
