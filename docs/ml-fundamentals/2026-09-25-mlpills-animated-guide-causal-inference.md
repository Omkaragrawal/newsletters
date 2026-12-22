---
title: "An Animated Guide to Causal Inference"
source: "Machine Learning Pills"
date: 2026-09-25
topic: ml-fundamentals
tags: [causal-inference, statistics, experimentation]
link: "https://mlpills.substack.com/p/an-animated-guide-to-causal-inference"
gmail_thread: "1a0d82622e19b845"
---

## Summary

A four-minute animated video explainer on causal inference, built around whether a tutoring programme really raised exam scores. It introduces potential outcomes, shows why a naive comparison mixes the true effect with selection bias, and explains how randomisation and adjustment fix it, with a short tour of quasi-experimental methods. The email is a short description of the video.

## Key takeaways

- Each unit has two potential outcomes but you only observe one (the fundamental problem of causal inference), so effects are estimated as averages (ATE).
- A naive treated-vs-untreated comparison equals the effect on the treated plus selection bias; in the simulation the true effect is +5 points but the naive gap is +14.
- Randomised experiments remove selection bias; with observational data, adjusting for confounders (here, motivation) recovers the effect only under no unmeasured confounding, positivity and consistency.
- Wider toolkit: matching and propensity scores, instrumental variables, difference-in-differences, regression discontinuity.

## Links

- [An Animated Guide to Causal Inference](https://mlpills.substack.com/p/an-animated-guide-to-causal-inference) — The video post itself.

## Worth learning next

- Designing A/B tests for backend changes and reading results without selection bias.
- Difference-in-differences for measuring the impact of a rollout you could not randomise.

## Source

- Issue on the web: https://mlpills.substack.com/p/an-animated-guide-to-causal-inference
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d82622e19b845)
