---
title: "Decisions, Decisions: AI's Toughest Tradeoffs"
source: "Towards Data Science"
date: 2026-10-22
topic: ai-engineering
tags: [llm-routing, model-selection, mcp, agent-skills, trade-offs]
link: ""
gmail_thread: "1a163b7f92f845db"
---

## Summary

A TDS "The Variable" digest arguing that as AI tools take over coding, documentation and charting, a practitioner's value shifts to making good trade-off decisions. The highlighted pieces cover open decision models (such as Jev) compared against a general generative LLM on routing accuracy and latency, the hidden cost of routing between models mid-session, and how to choose between packaging a capability as an agent skill or as an MCP server. Most-read items include a guide to OpenAI's Decisions API, six advanced agent architecture patterns beyond basic ReAct loops, and using NLP features in product data science.

## Key takeaways

- Small specialised decision models can be compared with a general LLM on concrete metrics (routing accuracy, latency) before adopting them; decide from data, not hype.
- Switching models mid-session is not free: the new model must re-read context, prompt caches are lost, and token and time costs can outweigh per-token savings from a cheaper model.
- Skill vs MCP server should be decided by asking what actually stops the LLM from ignoring the instructions; in the featured case neither option alone was enough and a third approach won.
- Other picks: on-premise RAG without a GPU, applying software engineering discipline when agents write data science code, and reading answer distributions directly from logits.

## Links

### Highlights

- [Jev Your Engines: Seven Open Decision Models vs. a Generative LLM](https://towardsdatascience.com/jev-your-engines-seven-open-decision-models-vs-a-generative-llm/) — Benchmarks seven open decision models against a generative LLM on routing banking support requests, comparing accuracy and latency; two of the decision models (Kev and Verdict) beat the LLM baseline, and the post ends with advice on picking one for your needs.
- [The Hidden Cost of LLM Routing: Why Switching Models Costs More](https://towardsdatascience.com/the-hidden-cost-of-llm-routing-why-switching-models-costs-more/) — Shows that switching models mid-session throws away the cached context, so the whole conversation is reprocessed; sticky routing keeps costs down while per-request gateway routing drives up recomputation.
- [Skill or MCP Server? Ask What Stops the LLM From Disobeying](https://towardsdatascience.com/skill-or-mcp-server-ask-what-stops-the-llm-from-disobeying/) — Compares agent skills, which only advise the model, with MCP servers, which enforce rules in code, and lands on context assembly: keeping acceptance criteria out of the coding agent's context so it cannot write code to the test.

### Most-read stories

- [A Practical Guide to OpenAI's New Decisions API](https://towardsdatascience.com/a-practical-guide-to-openais-new-decisions-api/) — Walks through the beta /v1/decisions endpoint, which returns typed yes/no probabilities, choices and scores, with Python examples for routing a support message, spotting missing details in a document and judging parcel damage from a photo; unlike Jev it accepts images, but Jev claims lower latency and price.
- [Agentic Systems: A Practitioner's Guide to 6 Advanced Architectural Patterns](https://towardsdatascience.com/agentic-systems-a-practitioners-guide-to-6-advanced-architectural-patterns/) — Covers the ReAct loop, sequential multi-agent workflows, an adaptive router, supervisor and workers, reflection loops and autonomous swarms, with trade-offs for each plus context engineering and human-in-the-loop control.
- [How to Leverage NLP for Product Data Science](https://towardsdatascience.com/how-to-leverage-nlp-for-product-data-science/) — Shows how text features from classification, topic modelling and embeddings add earlier signals to churn, lifetime value, segmentation, pricing and other behavioural models.

### Other highlights

- [AI Harms and Their Technical Causes](https://towardsdatascience.com/ai-harms-and-their-technical-causes/) — Uses the Character.AI case to explain product liability for AI, and links harms to design and training choices that better data curation, human oversight and testing could reduce.
- [A Scaffold at the Gate: Building AI Applications That Can Evolve](https://towardsdatascience.com/a-scaffold-at-the-gate-building-ai-applications-that-can-evolve/) — Argues that when agents write the code, architectural baselines, separation of concerns and design patterns, packaged as reusable project scaffolds, keep AI applications maintainable.
- [RAG On-Premise](https://towardsdatascience.com/rag-on-premise/) — A ShipAI project: question answering over internal regulatory documents with no GPU, using Python for chunking and embeddings, Qdrant for search, Ollama for answers and an ASP.NET Core API; a semantic cache was dropped because near-identical questions with opposite answers hit the wrong entry.
- [Both Charts Are Right. So Why Do They Disagree?](https://towardsdatascience.com/both-charts-are-right-so-why-do-they-disagree/) — Explains Simpson's paradox with a treatment comparison where one option wins in every subgroup but loses overall because the groups are different sizes.
- [How Many Guesses Does It Take to Crack an AI's "Random" Number?](https://towardsdatascience.com/how-many-guesses-does-it-take-to-crack-an-ais-random-number/) — Reads answer probabilities from open models' logits and measures Shannon, min- and guessing entropy, finding instruction-tuned models such as Qwen2.5 and OLMo heavily favour a few numbers like 47, so models should never stand in for a random generator.
- [What OpenAI's 719 Math Papers Mean for Data Science](https://towardsdatascience.com/what-openais-719-math-papers-mean-for-data-science/) — Picks results from OpenAI's batch of math papers that touch data work, such as edit-distance estimation, clustering, sampling and data retention, and notes how far theory is from usable tools.
- [Cyclic Partition](https://towardsdatascience.com/cyclic-partition/) — A ShipAI video on a C++ partitioning method that chains moves so each displaced value needs about one assignment instead of Hoare's 1.5, which pays off for large objects but not for plain integers.

## Packages and tools

- [Jev](https://typesafe.ai/blog/jev-1-14) — TypeSafe AI's decision model, the baseline for the decision-model comparisons. · area: ai-llm
- [OpenAI Python SDK](https://github.com/openai/openai-python) — Official client; recent versions expose the beta Decisions API through client.decisions.create(). · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io/) — Open protocol for exposing tools to LLM agents, weighed against agent skills. · area: ai-llm
- [Qdrant](https://qdrant.tech/) — Vector database used for retrieval in the on-premise RAG project. · area: databases-orms
- [Ollama](https://ollama.com/) — Runs open models locally, generating answers in the on-premise RAG project. · area: ai-llm
- [ASP.NET Core](https://dotnet.microsoft.com/en-us/apps/aspnet) — .NET web framework for the RAG project's API layer. · area: web-frameworks

## Worth learning next

- Measuring cache hit rate and total session cost before adding an LLM router to a Node.js service.
- When to expose a tool via MCP versus enforce it in code (deterministic guards around model output).

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a163b7f92f845db)
