---
title: "How to Fine-Tune an LLM with Unsloth: A Simple, Practical Guide"
source: "AI Engineering Insider"
date: 2026-12-03
topic: ai-engineering
tags: [fine-tuning, qlora, lora, small-models, evals]
link: "https://aiengineeringinsider.substack.com/p/how-to-fine-tune-an-llm-with-unsloth"
---

## Summary

A practical QLoRA fine-tuning walkthrough with Unsloth for small models (1B-8B) on consumer hardware. It explains when fine-tuning is the right tool (behaviour and strict formats, not new facts), how QLoRA and Unsloth's kernels cut memory, a five-step workflow with recommended hyperparameters, and measured before/after results on text-to-SQL and an unseen intent taxonomy.

## Key takeaways

- Fine-tune for behaviour: strict output formats (SQL, JSON, routing codes), consistent style, or task accuracy on a compact model; not for teaching encyclopedic facts.
- Full fine-tuning needs ~16 bytes/parameter (1.7B model ~27 GB); QLoRA freezes a 4-bit base and trains small LoRA adapters (<1% of weights). Unsloth adds chunked cross-entropy and fused kernels to save memory and time.
- Conservative defaults: r=8, alpha=8, dropout=0, target all seven linear layers (q/k/v/o and gate/up/down); attention-only LoRA underperformed.
- Mask prompts (completion-only loss) so training learns the answer, not the instructions; use adamw_8bit, cosine schedule, LR around 2e-4; split train/validation/test strictly.
- Evaluate before vs after on held-out data: task accuracy with execution checks, format compliance (no markdown fences or think-tag leakage), general retention, and re-test after merging or GGUF export.
- Results on an M4 Pro in ~75 s: SQL exact match 25% to 37.5%, execution match 45% to 55%, no retention loss; an unseen intent taxonomy went from 0% to about 69%.

## Worth learning next

- Serving a LoRA-tuned small model behind an internal API (vLLM adapters or Ollama GGUF) for a narrow classification/routing task.
- Building an automated eval harness that gates model or prompt changes.
