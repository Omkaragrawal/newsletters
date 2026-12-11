---
title: "How LLMs See a Picture"
source: "ByteByteGo"
date: 2026-12-02
topic: ml-fundamentals
tags: [multimodal, vision-transformer, transformers, embeddings, llm]
link: "https://blog.bytebytego.com/p/how-llms-see-a-picture"
---

## Summary

Explains how multimodal LLMs take an image as input: the image is cut into patches, a vision encoder turns them into contextual visual features, and a connector maps those into the language model's embedding space so visual and text tokens can be processed together. It also covers how training aligns vision and language, why higher resolution costs more compute and context, and the difference between early-fusion and late-fusion (cross-attention) architectures.

## Key takeaways

- Transformers are not text-specific; anything turned into a suitable sequence of vectors can be processed. Images become a grid of fixed-size patches, each projected into a patch embedding plus a positional embedding (the ViT recipe).
- The vision encoder's attention lets regions inform each other, producing distributed visual features rather than readable labels or hidden captions.
- A connector (a projection layer or small MLP) maps encoder outputs into the LLM's embedding dimensions; some connectors also pool features to cut the number of visual tokens.
- A "visual token" is a vector occupying an input position, not an entry in the text vocabulary. The answer is still generated one text token at a time.
- Doubling width and height at a fixed patch size gives 4x the patches, so image-heavy prompts consume more compute and context than they look. File size compression does not reduce visual token cost.
- Training stages (encoder pretraining, alignment on image-text pairs, visual instruction tuning, frozen vs joint updates) are design choices, not a fixed recipe.

## Worth learning next

- How vision input is priced and token-counted by the LLM APIs you use, and resizing images server-side before sending them.
- CLIP-style contrastive image-text training, the basis for most vision encoders.
