---
title: "Waymo vs Tesla: Two Ways to Build Self-Driving Cars"
source: "ByteByteGo"
date: 2026-08-17
topic: ml-fundamentals
tags: [autonomous-driving, computer-vision, distillation, simulation, scaling-laws, case-study]
link: "https://blog.bytebytego.com/p/waymo-vs-tesla-two-ways-to-build"
gmail_thread: "1a0105e99b06ed5a"
---

## Summary

ByteByteGo compares how Waymo and Tesla build self-driving systems, stage by stage: sensing, representation, prediction, planning, validation and training. Waymo fuses cameras, lidar and radar into an explicit, inspectable world state, uses prior HD maps and validates every planned trajectory with a separate onboard layer. Tesla relies on cameras only, learns its representation with dozens of networks, and today depends on a human driver (or safety monitors) as the verifier. The article's thread is one question asked at each stage: how much is fixed in advance in a checkable form, and how much is computed live by a model you can't inspect.

## Key takeaways

- Keep an inspectable intermediate state: Waymo's foundation model outputs structured objects, attributes and roadgraph elements, which lets it run safety checks at inference time, replay and edit scenarios cheaply in simulation, and give training a concrete thing to score. A learned end-to-end representation captures more nuance but can't be checked against explicit rules.
- Measured vs derived values: lidar measures distance by pulse time-of-flight; cameras infer depth and can confuse a large far object with a small near one. Measurement costs money and adds failure points; inference is cheap but can be wrong.
- Two independent components must agree before the car moves: large Teacher models are distilled into onboard Student models, and a separate validation layer checks each trajectory. Like an assertion in code, the validator is only as good as its criteria.
- Carry several weighted futures per road user instead of one prediction; it costs compute every cycle but avoids brittleness exactly where prediction matters. Waymo found motion-forecasting quality follows a power law in training compute over 500,000 hours of driving, as in LLMs.
- Safety numbers answer different questions: Waymo's 220.6M rider-only miles (94% fewer serious-injury crashes than humans in the same areas, data downloadable) measure driverless outcomes; Tesla's "7x fewer collisions" compares supervised FSD with manual driving and counts a crash as engaged if FSD was on within 5 seconds before it.
- Training loops: Waymo's Driver, Simulator and Critic share one foundation model, with RL inside simulation and an outer loop that turns Critic-flagged real-world mistakes into training data. Tesla uses fleet telemetry (2.5B packages in one quarter) and clusters of 100,000+ H100-equivalent GPUs.

## Links

- [The Waymo Driver](https://waymo.com/waymo-driver/) — Waymo's overview of its sensor suite (lidar point clouds, cameras, radar), prior mapping and multi-path prediction. (not read: fetch limit)
- [Beginning fully autonomous operations with the 6th-generation Waymo Driver](https://waymo.com/blog/2026/02/ro-on-6th-gen-waymo-driver) — The February 2026 sixth-gen system: 13 cameras with a 17MP imager, 4 lidars, 6 radars and audio receivers, overlapping coverage out to 500 metres. (not read: fetch limit)
- [Demonstrably Safe AI For Autonomous Driving](https://waymo.com/blog/2025/12/demonstrably-safe-ai-for-autonomous-driving) — Waymo's foundation model (sensor fusion encoder plus a Gemini-based driving VLM feeding a world decoder), Teacher-to-Student distillation, the onboard validation layer and the Driver/Simulator/Critic loops. (not read: fetch limit)
- [New Insights for Scaling Laws in Autonomous Driving](https://waymo.com/blog/2025/06/scaling-laws-in-autonomous-driving/) — Waymo research showing motion forecasting improves as a power law with compute and data, including in closed-loop simulation. (not read: fetch limit)
- [Waymo Safety Impact](https://waymo.com/safety/impact) — Waymo's hub of rider-only mileage and crash-rate comparisons with human drivers, with peer-reviewed methods and downloadable data. (not read: fetch limit)
- [Tesla AI & Robotics](https://www.tesla.com/AI) — Tesla's description of per-camera networks, bird's-eye-view outputs, 48 networks trained over about 70,000 GPU hours, planning under uncertainty and fleet-clip evaluation. (not read: fetch limit)
- [Full Self-Driving (Supervised)](https://www.tesla.com/support/fsd) — Tesla's support page on driver supervision and the strikeout system that disables FSD after repeated inattention. (not read: fetch limit)
- [FSD (Supervised) Vehicle Safety Report](https://www.tesla.com/fsd/safety) — Tesla's comparison of collisions with FSD engaged versus manual driving, its 5-second attribution window and its telemetry paths. (not read: fetch limit)
- [Autopilot and Full Self-Driving Capability](https://www.tesla.com/en_IE/support/autopilot) — Tesla support page describing camera-only Tesla Vision on Model 3 and Model Y. (not read: fetch limit)
- [Tesla Q1 2026 Update](https://assets-ir.tesla.com/tesla-contents/IR/TSLA-Q1-2026-Update.pdf) — Quarterly shareholder deck with fleet mileage, 1.28M FSD subscriptions, the driverless service cities and the v14.3 RL stage. (not read: fetch limit)

## Worth learning next

- Teacher-student distillation and why production systems pair a generative model with a rule-based validator (same pattern as guardrails around LLM agents).
- Scaling laws beyond language models, and how to design closed-loop evaluation for systems whose actions change their own inputs.

## Source

- Issue on the web: https://blog.bytebytego.com/p/waymo-vs-tesla-two-ways-to-build
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0105e99b06ed5a)
