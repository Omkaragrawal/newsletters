---
title: "Many Small Steps for Robots, One Giant Leap for Mankind"
source: "Not Boring"
date: 2026-01-16
topic: business-strategy
tags: [robotics, startups, vertical-integration, ai-training-data, bitter-lesson, moats]
link: "https://www.notboring.co/p/robot-steps"
gmail_thread: "19bc71c99d475c56"
---

## Summary

A co-written essay by Packy McCormick and Evan Beard, CEO of Standard Bots, on two strategies for robotics. The "Giant Leap" view (most venture money, the humanoid and foundation-model labs) bets that enough compute, models and data will cross a threshold after which robots can do anything. Beard argues instead for "climbing the gradient of variability": deploy useful robots now on jobs between rigid motion replay and full autonomy, get paid by customers to collect robot-specific data (including failure and intervention data), and grow capability one use case at a time. The essay explains why internet video and simulation can't replace on-robot data, why vertical integration matters while the market is young, and why small distilled models may capture most of the value.

## Key takeaways

- Robotics is bottlenecked on data, the reverse of LLMs: the architectures (diffusion policies, VLAs, action chunking) exist, but models only interpolate inside their training distribution, so each task needs data from your robot, doing that task, in that environment.
- Video lacks force, friction, torque and compliance, and needs orders of magnitude more data to map pixels to actions; a study of 2,200+ people found that watching skill videos raised confidence but not performance (the "embodiment gap").
- Simulation works for locomotion because physics is tractable, rewards are easy to define and resets are free; real factory tasks (soft materials, tight tolerances, unwritable rewards, costly resets) break that. Sim is most useful after deployment, to replay and multiply real failure cases.
- Data aligned with your own hardware is claimed to be 100-1,000x more efficient, which is the argument for building the arm, torque sensing, firmware (60 kHz motor commutation, 100 Hz AI control) and data tools in-house.
- "Parameter count scales with variability, not with value": a task-constrained robot can run a small model distilled from a larger base, which is cheaper, faster and easier to debug.
- Standard Bots' numbers as stated: 300+ robots deployed, a $24M revenue run rate at year end, and gross profit that pays back acquisition cost within about 60 days.
- On the Bitter Lesson: you can't out-scale rivals without training data, and deployment is how you get it; if models commoditise, whoever owns the customer relationship wins ("commoditise your complements").

## Links

- [Shoeboxed](https://www.shoeboxed.com/) — The campus startup the two authors worked at together, which still exists. (not read: homepage)
- Robot demo clips the essay cites (walking, backflipping, dancing, unpacking groceries, cooking, folding laundry, doing dishes) on [Reddit](https://www.reddit.com/r/singularity/comments/1q8uk7o/atlas_ends_this_years_ces_with_a_backflip/) and [YouTube](https://www.youtube.com/watch?v=gyURDZB7imo) — Examples of lab progress in humanoid and manipulation demos. (not read: failed)
- [Interactive robotics spectrum](https://claude.ai/public/artifacts/bbb099af-26cf-4327-b4e1-f98b28f73d25) — An interactive chart of use cases from motion replay to full autonomy, made for the essay. (not read: failed)
- [ABB Q1 2025 results](https://new.abb.com/news/detail/125276/q1-2025-results) — ABB plans to spin off its robotics division, second largest in the world with about $2.3B of 2024 revenue, as a separately listed company in Q2 2026.
- [Vertical Integrators](https://www.notboring.co/p/vertical-integrators) — Packy's argument that companies combining proven technologies and building deep in-house capabilities will be the big winners of the physical-world era, because "the integration is the innovation".
- [Diffusion Policy (Toyota Research Institute)](https://www.tri.global/research/diffusion-policy-visuomotor-policy-learning-action-diffusion) — Treats robot control as a conditional denoising process; it beat prior robot-learning methods by about 47% on average across 12 manipulation tasks, helped by receding-horizon control and a time-series diffusion transformer.
- [RT-2 (Google DeepMind)](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/) — A vision-language-action model trained on web and robot data; success on unseen objects and scenes rose from 32% (RT-1) to 62%, and chain-of-thought lets it plan multi-step tasks.
- [ALOHA Unleashed](https://arxiv.org/html/2410.13126v1) — Over 26,000 real demonstrations on ALOHA 2 plus a transformer policy with a diffusion loss teach bimanual tasks like hanging shirts and tying shoelaces; the catch is one model per task and lots of human demos.
- [RDT-1B](https://arxiv.org/abs/2410.07864) — A 1.2B-parameter diffusion foundation model for two-arm manipulation, using a shared action space across robots; after fine-tuning it generalises zero-shot to new objects and learns new skills from 1 to 5 demos.
- [Skild AI: Learning by Watching](https://www.skild.ai/blogs/learning-by-watching) — Skild argues teleoperation can't scale and human video can be robotics' internet-scale data, claiming new skills from video with under an hour of robot data. The essay disputes how much this shows.
- [Skild AI Series C](https://www.skild.ai/blogs/series-c) — A $1.4B SoftBank-led round at a valuation above $14B; Skild says revenue reached about $30M within a few months of 2025.
- [Sporks of AGI (Sergey Levine)](https://sergeylevine.substack.com/p/sporks-of-agi) — Surrogate data (simulation, human video, handheld grippers) carries domain gaps that stronger models learn to exploit, so real data matching deployment conditions stays essential and surrogates are only supplements.
- [Physical Intelligence](https://www.pi.website/) — The foundation-model robotics lab (π) the essay contrasts with; its CEO led Standard Bots' Series A. (not read: homepage)
- [Kardas and O'Brien study on learning from videos](https://pubmed.ncbi.nlm.nih.gov/29451427/) — Watching more instructional videos made people more confident about physical skills without making them better at them. (not read: failed)
- [Waymo: demonstrably safe AI](https://waymo.com/blog/2025/12/demonstrably-safe-ai-for-autonomous-driving) — Waymo reports 100M+ fully autonomous miles with over 10x fewer serious-injury crashes than human drivers, a foundation model behind its Driver, Simulator and Critic, teacher-to-student distillation, and two learning loops (RL in sim and flagged real-world drives).
- [The Physical AI Deployment Gap (a16z)](https://www.a16z.news/p/the-physical-ai-deployment-gap) — Why lab advances haven't reached production robots: distribution shift, near-perfect reliability needs, edge latency, enterprise integration, outdated safety certification and maintenance; closing it needs tooling for deployment-time data, reliability and safety.
- [Elon Musk predicts 10 billion humanoids by 2040 (Reuters)](https://www.reuters.com/technology/elon-musk-10-billion-humanoid-robots-by-2040-20k-25k-each-2024-10-29/) — Musk's forecast of humanoids costing $20-25K each, which the essay uses to argue legs are costly overkill for most industrial jobs. (not read: failed)
- [Figure Series C](https://www.figure.ai/news/series-c) — Figure raised over $1B at a $39B post-money valuation, led by Parkway Venture Capital with NVIDIA, Brookfield, Intel Capital, Qualcomm and others.
- [WSJ on Tesla Optimus](https://www.wsj.com/tech/elon-musk-optimus-robots-7196d53e) — Reporting where former Tesla engineers doubt humanoids suit most factory jobs better than task-shaped robots. (not read: paywall)
- [Matic](https://maticrobots.com/) and [1X Neo](https://www.1x.tech/neo) — Home robots that the essay says "get paid to learn" in homes, Matic starting with vacuuming and mopping, Neo with teleoperation while collecting data. (not read: homepage)
- [Vertical Integrators, Part II](https://www.notboring.co/p/vertical-integrators-part-ii) — Argues a new techno-economic paradigm needs integrators to rebuild bottlenecked industries (manufacturing, energy, mining), and that megafunds now make it possible to back them.
- [The Final Offshoring](https://finaloffshoring.com/) — Jacob Rintamaki's paper on robotics, quoted for the idea of robots that can quickly and cheaply be made to do one thing very well. (not read: failed)
- [Robust Autonomy Emerges from Self-Play (Apple)](https://machinelearning.apple.com/research/robust-autonomy-emerges) — A driving policy trained only by self-play on 1.6 billion simulated km (GigaFlow) beats prior benchmarks and averages 17.5 simulated years between incidents; the essay cites it for its very small planning model.
- [The Bitter Lesson (Rich Sutton)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Sutton's 2019 essay that general methods that scale with compute beat hand-engineered approaches over the long run. (not read: failed)
- [Elon Dreams and Bitter Lessons (Stratechery)](https://stratechery.com/2024/elon-dreams-and-bitter-lessons/) — Ben Thompson argues that starting with a bold goal and engineering costs down (SpaceX, Tesla's camera-only FSD) may beat Waymo's sensor-heavy approach, tying it to the Bitter Lesson while admitting the outcome is uncertain.
- [The Secret Tesla Motors Master Plan](https://www.tesla.com/secret-master-plan) — Tesla's first master plan, cited as the iterative, customer-funded path that gave Tesla the data to scale. (not read: failed)
- [The Electric Slide](https://www.notboring.co/p/the-electric-slide) — Argues China open-sources AI because it controls the "Electric Stack" (batteries, magnets, motors, power electronics), whose costs fell about 99% since 1990, and that the US must rebuild that manufacturing.

## Worth exploring next

- Distillation from large teacher models into small task-specific students, the same pattern Waymo and Standard Bots describe, applied to LLM features in a backend.
- Data flywheels: designing products so real usage (including failures) becomes training or evaluation data.

## Source

- Issue on the web: https://www.notboring.co/p/robot-steps
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bc71c99d475c56)
