---
title: "Turing Award Winner: Early AI, LLM Predictions, Causality | Judea Pearl"
source: "The Peterman Pod"
date: 2026-07-27
topic: ml-fundamentals
tags: [causality, bayesian-networks, llm-limitations, ai-history, podcast]
link: "https://www.developing.dev/p/turing-award-winner-early-ai-llm"
gmail_thread: "19fa3b8225da3e3f"
---

## Summary

Ryan Peterman interviews Judea Pearl, the Turing Award winner behind Bayesian networks and the modern theory of causal inference, with a full transcript in the email. Pearl traces his path from a history-of-science style of schooling and electrical engineering to AI, recalls early work such as proving that alpha-beta pruning is optimal, and explains how expert systems' failure to combine uncertainty led him to Bayesian networks. He then describes realising probability alone was not enough, which led to his causal hierarchy, and places LLMs on that ladder: they appear to reason causally only because they learn from text that people already interpreted. He closes on dogmatism in academia and why world models beat memorisation.

## Key takeaways

- Pearl's ladder of causation has three levels: association (what does seeing X tell me about Y), intervention (what happens if I make X happen) and counterfactuals (what would have happened had X been different, given what actually happened); you cannot climb a level using data alone without extra assumptions.
- LLMs don't break that rule: they don't read raw data but text written by people who already interpreted it, so they inherit higher-level causal knowledge together with the authors' biases, and they struggle like anyone else when given raw data to explain.
- Expert systems in the 1980s broke on uncertainty because rule-based certainty factors don't combine the way probabilities do; full probability tables were seen as exponentially expensive until Bayesian networks made inference tractable by exploiting structure.
- Causal models are modular: when one part of a system changes (the charger moves in a new car model), you update one component instead of re-eliciting everything, which only works if the model is built in the causal direction.
- Pearl doubts LLMs alone lead to AGI without an understanding of causality; he likens real learning to a curious baby experimenting with toys to gain control of its environment, and warns that a robot with that drive would treat people as part of the environment to control.
- He prefers world models over memorisation: derive answers from a few compact principles, as physics and maths do, rather than storing questions and answers.

## Links

- [Episode page (The Peterman Pod)](https://www.developing.dev/p/turing-award-winner-early-ai-llm) — Full transcript with chapter timestamps; the YouTube, Spotify and Apple links are tracking redirects in the email. (not read: fetch limit)

## Worth learning next

- The do-operator and back-door adjustment, for analysing A/B tests and observational product data.
- Bayesian networks and belief propagation basics.
- Why LLM agents need explicit causal checks when debugging production incidents from raw logs.

## Source

- Issue on the web: https://www.developing.dev/p/turing-award-winner-early-ai-llm
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fa3b8225da3e3f)
