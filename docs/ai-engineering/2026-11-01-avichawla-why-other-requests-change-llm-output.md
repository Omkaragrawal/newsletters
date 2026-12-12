---
title: "Why Other Requests Change Your LLM's Output"
source: "Daily Dose of Data Science"
date: 2026-11-01
topic: ai-engineering
tags: [llm-inference, floating-point, batching, rag, agent-harness]
link: "https://blog.dailydoseofds.com/p/why-other-requests-change-your-llms"
gmail_thread: "1a193a0b74c1a1aa"
---

## Summary

The main piece explains why temperature-0 inference is not deterministic in practice: GPU kernels choose a reduction strategy based on batch size, so the order of floating-point additions (and therefore the logits) depends on which other requests share your batch. A near-tie between two tokens can flip, and the whole completion diverges from there. The fix is batch-invariant kernels, now exposed as flags in the major inference engines at a throughput cost. The issue also covers a "Unified Harness Protocol" for running tasks on any coding-agent harness and a Cornell/ASAPP paper on retriever-free RAG that walks a document tree with a decision model.

## Key takeaways

- Floating-point addition is not associative: in fp16, 1024 + 0.4 + 0.4 stays 1024 left-to-right but becomes 1025 if the small values are summed first.
- Small batches trigger split reductions (split-K in matmul, split-KV in attention) across SMs; large batches reduce each row on one SM. Different batch size, different addition order, slightly different logits. The same batch twice is bitwise identical.
- Thinking Machines sampled 1,000 temperature-0 completions from Qwen3-235B and got 80 distinct outputs; with batch-invariant kernels all 1,000 matched.
- Flags: `VLLM_BATCH_INVARIANT=1` (vLLM, beta), `--enable-deterministic-inference` in SGLang (roughly 25-45% slowdown). Turn them on for evals and RL rollouts, where sampler and trainer must agree bitwise.
- Continuous batching makes drift worse in production because the batch around a request changes at every decode step.
- Retriever-free RAG: a decision model scores "is this relevant?" for all candidates in one pass while walking a clustered document tree; top-1 hit rate on Natural Questions was 65.4% vs 48.0% for embeddings + 8B reranker, though pruned branches are lost for good.
- Switching only the agent harness (same model) changed task cost by 32-53% in the cited benchmark, so the harness is a cost lever, not just a UX choice.

## Links

- [Continuous batching in LLMs](https://www.dailydoseofds.com/guides/continuous-batching-in-llms/) — The guide the main section's heading links to, relevant because continuous batching changes your batch at every decode step. It covers why static batching idles the GPU on uneven outputs, iteration-level scheduling, vLLM's V1 scheduler, token budgets and preemption.
- [Retriever-Free Retrieval: Navigating Documents with Decision Models](https://arxiv.org/abs/2610.35868) — The paper behind the retriever-free RAG section. Its DecisionRAG method has decision models judge many candidates jointly in one forward pass while walking a document hierarchy, with no first-stage retriever or task-specific training, and it beats dense retrieval plus an 8B reranker by 13.8 R@1 points on MultiDoc2Dial and 17.4 Hit@1 points on Natural Questions.

## Packages and tools

- [HarnessRouter](https://github.com/HarnessRouter/harnessrouter) — Open-source server for the Unified Harness Protocol (UHP): send a task with a harness_id and it runs that harness's native loop and streams back progress, files and output; supports 30 harness bases (sponsored). · area: ai-llm
- [Codex](https://www.npmjs.com/package/@openai/codex) — OpenAI's coding agent, one of the harnesses UHP plugs in. · area: ai-llm
- [Claude Code](https://www.npmjs.com/package/@anthropic-ai/claude-code) — Anthropic's coding agent, another UHP harness. · area: ai-llm
- [Gemini CLI](https://www.npmjs.com/package/@google/gemini-cli) — Google's terminal agent, another UHP harness. · area: ai-llm
- [Model Context Protocol](https://modelcontextprotocol.io) — Tool protocol cited as the precedent for a harness protocol. · area: ai-llm
- [A2A](https://github.com/a2aproject/A2A) — Agent-to-agent communication protocol, cited alongside MCP and AG-UI. · area: ai-llm
- [AG-UI](https://github.com/ag-ui-protocol/ag-ui) — Agent-to-interface protocol, cited alongside MCP and A2A. · area: ai-llm
- [vLLM](https://github.com/vllm-project/vllm) — Serving engine with a beta batch-invariant mode (VLLM_BATCH_INVARIANT=1). · area: ai-llm
- [SGLang](https://github.com/sgl-project/sglang) — Serving framework with --enable-deterministic-inference, mostly 25-45% slower in LMSYS benchmarks. · area: ai-llm
- [DeepInfer](https://github.com/deepseek-ai/DeepInfer) — DeepSeek's inference engine; DEEPINFER_BATCH_INVARIANT=1 turns on batch-invariant kernels on NVIDIA GPUs. · area: ai-llm
- [Jev](https://vercel.com/ai-gateway/models/typesafe-ai/jev) — Decision model (version 1.13) used in the retriever-free retrieval paper to score relevance questions in one pass. · area: ai-llm
- [e5-base-v2](https://huggingface.co/intfloat/e5-base-v2) — Embedding model used offline to cluster Wikipedia paragraphs into the navigation tree. · area: ai-llm
- [Qwen3](https://huggingface.co/Qwen) — Qwen3-235B showed 80 unique completions at temperature 0; Qwen3-8B wrote the tree summaries. · area: ai-llm

## Worth learning next

- How continuous batching and split-K/split-KV kernels work in vLLM, and when reproducibility flags are worth the throughput hit.
- Benchmark a hierarchical/tree-navigation retriever against a vector-search + reranker pipeline on your own RAG data.

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/why-other-requests-change-your-llms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a193a0b74c1a1aa)
