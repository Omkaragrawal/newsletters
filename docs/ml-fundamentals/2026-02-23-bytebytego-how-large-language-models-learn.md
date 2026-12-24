---
title: "How Large Language Models Learn"
source: "ByteByteGo"
date: 2026-02-23
topic: ml-fundamentals
tags: [llm-training, loss-functions, gradient-descent, next-token-prediction, hallucinations]
link: "https://blog.bytebytego.com/p/how-large-language-models-learn"
gmail_thread: "19c8b59f0fa65986"
---

## Summary

An explainer of three ideas behind LLM training: the loss function (a single number for how wrong the model is), gradient descent (nudging billions of parameters downhill on that loss), and next-token prediction (the one task LLMs are actually trained on). It then uses these mechanics to explain predictable failures: confident answers to false premises, mistakes in rare languages, and reusing a memorised answer when a familiar puzzle is slightly changed.

## Key takeaways

- LLMs are scored on matching patterns in training data, not on being true; if wrong information is common in the data, reproducing it is rewarded.
- A usable loss must be specific, computable and smooth; accuracy is not smooth (you can't get 47.3 predictions right), which is why training optimises cross-entropy instead.
- Gradient descent is greedy, like walking downhill in fog, and can settle in a local dip; it is used because exhaustive search over hundreds of billions of parameters is impossible. SGD uses small random batches so huge datasets fit in memory.
- Context narrows the next-token distribution, which is why longer, more specific prompts tend to give better answers.
- Expect errors on low-resource languages and on near-copies of famous problems: the model pattern-matches to the familiar version instead of reasoning about the change. Verify output wherever accuracy matters.

## Worth learning next

- Cross-entropy loss and softmax worked through on a tiny example.
- How fine-tuning and RLHF change what the model is rewarded for compared with pre-training.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-large-language-models-learn
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c8b59f0fa65986)
