---
title: "DEV Community: Agent-hijacking tables, chatting with gzip, a SQLite job queue, and more!"
source: "DEV Community"
date: 2026-11-24
topic: security
tags: [prompt-injection, supply-chain-security, sqlite, job-queues, rag, digest]
link: ""
gmail_thread: "1a20fb62580d8c99"
---

## Summary
This weekly DEV Community newsletter announces the return of the CodeNewbie Podcast for Season 28, focused on building with AI, and lists seven favourite posts. Security leads the picks: a third-party marketing script that could rewrite a crypto deposit address after the Optimizely incident, and a prompt-injection range where a plain data table hijacked hardened models. The backend picks cover how far a job queue in a single SQLite file can go, why parallel reads made a Rust file transfer tool 4x slower on spinning disks, and why a RAG chunker recounts tokens for every chunk; WebMCP and a gzip "chatbot" round it out.

## Key takeaways
- Keep third-party and marketing scripts off pages that show sensitive values like payment or deposit details; any script on the page can change the DOM.
- Prompt injection does not need hidden instructions: plain-looking data in a table got past models that flagged every hidden prompt.
- A single SQLite file can serve as a job queue for modest workloads, but it has clear limits on concurrency and scale.
- Parallel I/O can hurt on hard drives because seeks dominate; measure on the real storage before adding parallelism.
- Treat token budgets as hard limits and recount after chunking, since tokenizer edge cases can push a chunk over (513 tokens in a 512-token chunk).

## Links

- [The CodeNewbie Podcast Is Back for Season 28](https://dev.to/codenewbie/the-codenewbie-podcast-is-back-for-season-28-2484) — Announces the new season with host Lauren Lee, focused on what happens under the hood when building with AI goes wrong; episodes every other Wednesday from December 2. (summary from the issue)
- [Tell Us Your Story and We Might Read It on the CodeNewbie Podcast](https://dev.to/codenewbie/tell-us-your-story-and-we-might-read-it-on-the-codenewbie-podcast-2840) — Invites developers to share incidents or wins, such as an agent deleting data or a double charge, for discussion on the show. (summary from the issue)

### Top 7

- [A Third-Party Script Can Rewrite Your Deposit Address](https://dev.to/azaleakuts/a-third-party-script-can-rewrite-your-deposit-address-35g5) — Lessons from the Optimizely incident and a practical approach to keeping marketing scripts away from pages that show a crypto address. (summary from the issue)
- [Can a plain table hijack an AI agent?](https://dev.to/edbrdi/can-a-plain-table-hijack-an-ai-agent-2pde) — Results from a prompt-injection practice range where plain data got past hardened models. (summary from the issue)
- [LLMs are compressors. So I chatted with gzip](https://dev.to/aws/llms-are-compressors-so-i-chatted-with-gzip-12ji) — A playful experiment turning gzip into a chatbot to show what compression and prediction share. (summary from the issue)
- [WebMCP in Practice - Turn an HTML Form into an Agent Tool](https://dev.to/playfulprogramming/webmcp-in-practice-turn-an-html-form-into-an-agent-tool-38ja) — Lets an agent fill in a web form while a person still decides when to submit it. (summary from the issue)
- [513 Tokens in a 512-Token Chunk: Why I Recount Every Chunk](https://dev.to/kameh0use/513-tokens-in-a-512-token-chunk-why-i-recount-every-chunk-4e2f) — Treats token budgets as hard limits, with benchmarks from building a Rust RAG chunker. (summary from the issue)
- [Parallel reads made my Rust file transfer tool 4x slower on hard drives](https://dev.to/yourneelsog/parallel-reads-made-my-rust-file-transfer-tool-4x-slower-on-hard-drives-4man) — Traces a slow transfer to disk seeks and rethinks parallelism for spinning drives. (summary from the issue)
- [How a job queue fits in one SQLite file](https://dev.to/piergiuseppe/how-a-job-queue-fits-in-one-sqlite-file-3if2) — Explores how far one SQLite file can go as a job queue and where it stops being enough. (summary from the issue)
- [Top 7 Featured DEV Posts of the Week](https://dev.to/devteam/top-7-featured-dev-posts-of-the-week-5559) — The DEV team's web post collecting this week's seven picks. (summary from the issue)

## Packages and tools

- [SQLite](https://sqlite.org/) — Embedded SQL database used as a single-file job queue · area: databases-orms
- [gzip](https://www.gnu.org/software/gzip/) — Compression tool turned into a toy chatbot to illustrate compression as prediction · area: utilities
- [WebMCP](https://github.com/webmachinelearning/webmcp) — Proposed browser API that lets web pages expose actions such as forms as tools for agents · area: ai-llm
- [Rust](https://www.rust-lang.org/) — Language used for the file transfer tool and the RAG chunker · area: runtime

## Worth learning next
- Review which third-party scripts load on your sensitive pages and add a Content Security Policy and Subresource Integrity.
- Compare a SQLite- or Postgres-backed queue with a dedicated broker for your own job volumes.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a20fb62580d8c99)
