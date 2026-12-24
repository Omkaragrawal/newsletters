---
title: "Sergey Levine: Current State of Humanoid Robotics, China & Future Predictions"
source: "The Developing Dev (Ryan Peterman)"
date: 2026-08-24
topic: ml-fundamentals
tags: [robotics, physical-ai, reinforcement-learning, podcast]
link: "https://www.developing.dev/p/sergey-levine-current-state-of-humanoid"
gmail_thread: "1a033ee962f9e338"
---

## Summary

Ryan Peterman interviews Sergey Levine, robotics researcher and co-founder of Physical Intelligence, with a full transcript in the email. Levine says robot learning is still at the "find what scales" stage that language models passed through before GPT-4, so demos show building blocks rather than scaling curves. He covers surprising emergent behaviours and semantically sensible mistakes, why data must be diverse rather than plentiful, why embodied robot data should come before human video, how "thinking" in text or images transfers skills across robot types, why manipulation's thin software stack may deploy faster than self-driving did, and what could still make humanoid robots slip. He recommends the ACT/ALOHA paper as the place to start.

## Key takeaways

- Scale only helps once you scale the right thing: transformers won over LSTMs because they scaled, not because they were elegant. Robotics is still finding its scalable recipe, so progress won't follow a predictable curve yet.
- Robot data isn't a fungible commodity: a welding arm logging a million welds a month just gets better at welding. A useful data flywheel needs diverse deployments, more like an education programme than a pile of oil.
- Pretrain on lots of embodied robot data first, then add human video: with enough multi-robot data, the model represents human and robot clips by task rather than by embodiment, even though it never saw humans in pretraining.
- Intermediate "thinking" transfers skills across robots, but in the right modality: text for high-level plans, generated images of the next milestone for spatial steps. This let a UR5 arm fold a T-shirt with no UR5 shirt-folding data.
- Generalization is a property of many trials, not one video: a mundane task on unseen objects in an unseen home is harder than a rehearsed backflip. Judge demos by long live runs (Physical Intelligence ran an espresso task for 13 hours).
- The main risk is reliability: robots only pay off when autonomous, so they need higher robustness than chatbots. Levine bets on reinforcement learning from deployment experience to close the last few percent (95% to near 100%).

## Links

- [Sergey Levine: Current State of Humanoid Robotics, China & Future Predictions](https://www.developing.dev/p/sergey-levine-current-state-of-humanoid) — The episode page with video and full transcript. (not read: fetch limit)
- [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (ACT / ALOHA)](https://arxiv.org/abs/2304.13705) — Levine's top paper pick: cheap hobbyist arms with leader-follower teleoperation plus a plain transformer policy handle very dexterous tasks; its open-source code is the usual robot-learning starter kit. (not read: fetch limit)
- [Physical Intelligence](https://www.physicalintelligence.company/) — Levine's company, behind the π0.5 and π*0.6 robot foundation models discussed in the episode. (not read: fetch limit)

## Packages and tools

- [ACT](https://github.com/tonyzhaozh/act) — Action Chunking with Transformers, open-source robot imitation-learning code from the ALOHA paper · area: ai-llm

## Worth learning next

- How vision-language-action models are trained and how RL from real deployment fine-tunes them.
- Why intermediate reasoning steps (text or images) help transfer, and how that parallels chain-of-thought in LLMs.

## Source

- Issue on the web: https://www.developing.dev/p/sergey-levine-current-state-of-humanoid
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a033ee962f9e338)
