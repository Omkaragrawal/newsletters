---
title: "How LLMs See a Picture"
source: "ByteByteGo"
date: 2026-12-02
topic: ml-fundamentals
tags: [multimodal, vision-transformer, transformers, embeddings, llm]
link: "https://blog.bytebytego.com/p/how-llms-see-a-picture"
gmail_thread: "1a2379ad8779f4b6"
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
- Concrete cost check from the Claude vision docs: an image costs about one visual token per 28 by 28 pixel tile, and images above the model's resolution cap are downscaled first, so resizing before upload controls the bill.

## Links

- [Attention Is All You Need](https://arxiv.org/html/1706.03762v7) — The 2017 paper that introduced the Transformer, which drops recurrence and convolution in favour of attention alone and set new machine translation results with far less training time.
- [Visual Instruction Tuning](https://arxiv.org/html/2304.08485v2) — The LLaVA paper: GPT-4 generates image-grounded instruction data from text descriptions, and a CLIP vision encoder is connected to the Vicuna language model through a projection and then instruction-tuned, giving strong multimodal chat and ScienceQA results.
- [Vision Transformer (ViT) in Hugging Face Transformers](https://huggingface.co/docs/transformers/model_doc/vit) — Library documentation for ViT, which treats fixed-size image patches as a token sequence; it covers the config, image processor and model classes plus a ready-made image classification pipeline, and explains that checkpoint names encode patch size and input resolution.
- [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](https://arxiv.org/html/2010.11929v2) — Google Research paper that applies a plain Transformer to sequences of image patches and shows that, with large-scale pretraining, it matches or beats strong convolutional networks at lower pretraining cost.
- [Claude vision](https://platform.claude.com/docs/en/build-with-claude/vision) — API guide for sending images to Claude by base64, URL or file ID; it gives the visual token formula (roughly one token per 28 by 28 pixel tile), says oversized images are downscaled to a per-model resolution cap, and lists per-request image count and file size limits.

## Packages and tools

- [Hugging Face Transformers](https://github.com/huggingface/transformers) — Model library whose ViT classes and image-classification pipeline are one of the article's references. · area: ai-llm
- [Claude vision API](https://platform.claude.com/docs/en/build-with-claude/vision) — Image input for Claude models, with per-image visual token costs and size limits. · area: ai-llm

## Worth learning next

- How vision input is priced and token-counted by the LLM APIs you use, and resizing images server-side before sending them.
- CLIP-style contrastive image-text training, the basis for most vision encoders.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-llms-see-a-picture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2379ad8779f4b6)
