---
title: "Proximal Policy Optimization in RL"
source: "Daily Dose of Data Science"
date: 2026-06-15
topic: ml-fundamentals
tags: [reinforcement-learning, ppo, rlhf, alignment]
link: "https://blog.dailydoseofds.com/p/proximal-policy-optimization-in-rl"
gmail_thread: "19ec7f2282130ce8"
---

## Summary

Announcement of Part 8 of the Daily Dose of Data Science reinforcement learning course, covering Proximal Policy Optimization (PPO). The email explains why PPO matters (it underpinned the first RLHF for ChatGPT and is the reference point for DPO, GRPO and Constitutional AI) and lists what the chapter teaches, from trust regions and the clipped objective to a from-scratch LunarLander implementation. The chapter itself is on the course site.

## Key takeaways

- Large policy updates can collapse a policy irreversibly; PPO keeps each update inside a trust region so training stays stable.
- The clipped surrogate objective is the core trick; a KL-penalty variant is the one used in LLM alignment.
- Later methods are reactions to PPO: DPO removes the RL loop entirely, GRPO changes advantage estimation to drop the learned critic, and Constitutional AI changes the reward signal but keeps trust-region optimisation.
- PPO is where earlier ideas (value functions, policy gradients, actor-critic, GAE) combine into one working system, and it remains the default in robotics, games and agentic RL because it is short to implement and needs little tuning.

## Links

- [RL course Part 8: Proximal Policy Optimization](https://www.dailydoseofds.com/rl-course-part-8/) — This chapter: why big updates break policies, trust regions, the clipped objective, the full algorithm, the KL-penalty variant, training diagnostics, a LunarLander implementation and the link to RLHF. (not read: fetch limit)
- [RL course Part 7: Policy Gradients, REINFORCE, and Actor-Critic](https://www.dailydoseofds.com/rl-course-part-7/) — The previous chapter that PPO builds on. (not read: fetch limit)
- [RL course Part 6: Introduction to Deep RL and DQN](https://www.dailydoseofds.com/rl-course-part-6/) — Neural function approximation and DQN. (not read: fetch limit)

## Packages and tools

- [PyTorch](https://github.com/pytorch/pytorch) — Framework used for the from-scratch PPO implementation · area: ai-llm

## Worth learning next

- Read how GRPO differs from PPO, since GRPO is the common choice for reasoning-model RL today.
- Compare DPO with PPO-based RLHF in terms of what infrastructure each needs (reward model, critic, rollout workers).

## Source

- Issue on the web: https://blog.dailydoseofds.com/p/proximal-policy-optimization-in-rl
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ec7f2282130ce8)
