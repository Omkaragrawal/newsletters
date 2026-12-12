---
title: "Where RLHF actually gets expensive"
source: "newline (fullstack.io)"
date: 2026-11-13
topic: ml-fundamentals
tags: [rlhf, dpo, llm-training, alignment]
link: "https://www.newline.co/@Dipen/examples-of-reinforcement-learning-in-llm-apps-from-rlhf-to-safer-business-outputs--8aa0f102"
gmail_thread: "1a1d465df870e015"
---

## Summary

Walks through the RLHF pipeline (SFT, human preference pairs, reward model, PPO) using a customer-support chatbot example, and argues the surprise cost is not annotation but the training loop, which keeps four models in GPU memory at once. It then explains DPO as a simpler alternative that uses the same preference pairs without a reward model, and when to choose each.

## Key takeaways

- SFT trains token-level next-token prediction (format, instruction following); later stages judge whole responses, preferred vs rejected.
- Pairwise preference labels are more consistent across annotators than rating scales.
- PPO-based RLHF holds four models in memory: the policy, a frozen reference (for the KL penalty that limits drift), the reward model and PPO's value model; compute scales with all of them.
- DPO folds the preference signal into the policy loss, dropping the reward model; `beta` plays the role of the KL penalty. It still needs the frozen reference and offers fewer levers mid-training.
- Pick RLHF to tune the reward surface, encode complex refusal policies or chase shifting rules; pick DPO to start fast with a stable target.
- Neither method teaches facts; a model can learn persuasive but wrong answers, so customer-facing bots still need retrieval, eval sets and monitoring.

## Links

- [Examples of Reinforcement Learning in LLM Apps: From RLHF to Safer Business Outputs](https://www.newline.co/@Dipen/examples-of-reinforcement-learning-in-llm-apps-from-rlhf-to-safer-business-outputs--8aa0f102) — The full newline article behind this email; the public page shows only its introduction, which argues that aligning a model to human preferences can matter as much as its size, and it has no outbound links.

## Worth learning next

- When fine-tuning (SFT/DPO) is worth it versus prompting plus RAG for a backend LLM feature.
- RLAIF and AI-judged preference data, and their failure modes.

## Source

- Issue on the web: https://www.newline.co/@Dipen/examples-of-reinforcement-learning-in-llm-apps-from-rlhf-to-safer-business-outputs--8aa0f102
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d465df870e015)
