---
title: "Why Other Requests Change Your LLM's Output"
source: "Daily Dose of Data Science"
date: 2026-11-01
topic: ai-engineering
tags: [llm-inference, floating-point, batching, rag, agent-harness]
link: "https://blog.dailydoseofds.com/p/why-other-requests-change-your-llms"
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

## Worth learning next

- How continuous batching and split-K/split-KV kernels work in vLLM, and when reproducibility flags are worth the throughput hit.
- Benchmark a hierarchical/tree-navigation retriever against a vector-search + reranker pipeline on your own RAG data.
