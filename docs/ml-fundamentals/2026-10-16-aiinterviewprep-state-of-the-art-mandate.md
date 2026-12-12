---
title: "Advanced NLP Interview #2 - The State-of-the-Art Mandate"
source: "AI Interview Prep"
date: 2026-10-16
topic: ml-fundamentals
tags: [interview-prep, fine-tuning, reinforcement-learning, rlhf, llm-training]
link: "https://aiinterviewprep.substack.com/p/advanced-nlp-interview-2-the-state"
gmail_thread: "1a1438f77bfd9133"
---

## Summary

The scenario: a team has 2,000 labelled examples, no simulator and six weeks, and leadership wants reinforcement learning because leading systems use it. The post argues that picking a technique up front is the wrong answer; the kind of supervision you already hold decides. Supervised fine-tuning needs paired inputs and correct outputs, which the team has, while RL needs an environment or reward signal that scores the model's own actions, or a reward model trained on ranked outputs, which would itself be a labelling project. The recommended path is a prompt baseline in week one followed by fine-tuning on the 2,000 pairs, switching to RL only once outputs can be scored automatically.

## Key takeaways

- Think of a ladder of supervision: no data means rules or prompting, paired data means supervised learning, and a reward on actions in an environment makes RL possible.
- Supervised fine-tuning is capped by what the demonstrations show and struggles when quality only appears after a sequence of choices.
- RL's real cost is building the scorer: a simulator, an automatic evaluator or a preference dataset for a reward model.
- On a short timeline with no scorer, RL means weeks of plumbing before the first training run.
- The trigger to move to RL is an automatic scorer, because that scorer is the start of an environment.

## Links

- [Advanced NLP Interview #2 - The State-of-the-Art Mandate](https://aiinterviewprep.substack.com/p/advanced-nlp-interview-2-the-state) — The post itself, which cites no outside sources. It says the kind of supervision you hold picks the technique: with 2,000 labelled pairs and no simulator, start with a prompt baseline and supervised fine-tuning, and move to RL only once outputs can be scored automatically.

## Worth learning next

- Compare SFT, DPO and RLHF pipelines and what data each one needs.
- Practise building an automatic evaluator for an LLM feature, which serves both evals and possible RL later.

## Source

- Issue on the web: https://aiinterviewprep.substack.com/p/advanced-nlp-interview-2-the-state
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1438f77bfd9133)
