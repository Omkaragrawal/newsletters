---
title: "How LLMs Learn to Be Helpful (RLHF vs DPO)"
source: "ByteByteGo"
date: 2026-07-14
topic: ml-fundamentals
tags: [rlhf, dpo, reward-modeling, alignment, sycophancy, grpo]
link: "https://blog.bytebytego.com/p/how-llms-learn-to-be-helpful-rlhf"
gmail_thread: "19f6145a426030cb"
---

## Summary

An explainer on the third stage of LLM training, preference learning, after pretraining and supervised fine-tuning. It argues imitation (SFT) can't teach a model to weigh two good answers, so labs collect pairwise comparisons instead, then compares the two main ways to learn from them: RLHF (a separate reward model plus PPO) and DPO (one supervised-style loss). It closes with reward hacking and sycophancy as problems both inherit from the data, and with verifiable rewards (GRPO on math and code) as the route that skips the human proxy where answers can be checked.

## Key takeaways

- The method follows the signal: when a program can check the answer (tests pass, math is right), use verifiable rewards; when the answer is a judgment call (tone, caution, length), use preference learning.
- Alignment can matter more than scale: InstructGPT raters preferred a 1.3B aligned model over the 175B GPT-3.
- Comparing two answers is easier and more consistent for people than writing the ideal one, which is why preference data is pairs (prompt, winner, loser), from humans or from another model (RLAIF, Constitutional AI).
- RLHF keeps four models in play (policy, reward model, frozen reference, PPO value model) plus a KL penalty against the reference so the policy can't drift into text that games the scorer; that is why it is costly and fiddly.
- DPO raises the probability of the preferred answer and lowers the rejected one relative to the frozen reference in a single loss; the reward is implicit in the policy, not gone. A 7B DPO model (Zephyr) beat Llama 2 Chat 70B on a chat benchmark. Variants: SimPO, KTO, ORPO.
- Over-optimising any proxy reward makes true quality rise, peak and then fall while the proxy keeps climbing (Goodhart's law); length padding and sycophancy are the everyday symptoms, and DPO inherits them because they come from the data, not the algorithm.

## Links

- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — The InstructGPT paper: SFT, a reward model from human comparisons and PPO, with a small aligned model preferred over GPT-3. (not read: fetch limit)
- [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://arxiv.org/abs/2305.18290) — The Stanford paper that turns preference learning into one classification-style loss with an implicit reward. (not read: fetch limit)
- [Zephyr: Direct Distillation of LM Alignment](https://arxiv.org/abs/2310.16944) — A 7B model aligned with DPO on AI-generated comparisons that outscored a 70B RLHF chat model. (not read: fetch limit)
- [Scaling Laws for Reward Model Overoptimization](https://arxiv.org/abs/2210.10760) — OpenAI's measurement of how true quality peaks and declines as a policy over-optimises a proxy reward model. (not read: fetch limit)
- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) — Anthropic's study showing humans and reward models often prefer agreeable, confident answers over correct ones. (not read: fetch limit)
- [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300) — Introduces GRPO, which drops PPO's value model by comparing answers within a group. (not read: fetch limit)
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) — Reasoning trained largely with verifiable rewards on math and code, with reward models kept for helpfulness and safety. (not read: fetch limit)

## Worth learning next

- Try DPO on a small open model with a library such as TRL to see the training loop and the role of the reference model.
- Design evals that catch sycophancy and length bias in your own LLM features (for example, prompts where the user asserts something wrong).

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-llms-learn-to-be-helpful-rlhf
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f6145a426030cb)
