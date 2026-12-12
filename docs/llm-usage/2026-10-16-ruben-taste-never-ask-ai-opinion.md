---
title: "Taste."
source: "Ruben Hassid"
date: 2026-10-16
topic: llm-usage
tags: [prompting, sycophancy, prompt-design, llm]
link: "https://ruben.substack.com/p/taste"
gmail_thread: "1a142b03fdd117a7"
---

## Summary

Ruben Hassid argues that LLMs give the most likely, average answer and tend to agree with the user, so asking them for an opinion or "the best" option produces the same bland result for everyone. He gives six prompting habits to work around this: state your own opinion and ask the model to argue against it using only your data, ask for a spread of options with estimated probabilities, list and ban clichés before generating, ask for a deeper rather than a bigger version of a task, write a short "taste file" of preferences to put in the model's instructions, and revisit that file because taste changes. The examples are about writing and marketing, and the issue ends with a long promotion for paid workshops.

## Key takeaways

- Do not let the model judge its own work; give your view first and ask for the three strongest counter-arguments, each tied to a line from your own material.
- Asking for several answers with the probability that another model would give each one (verbalized sampling) produces more varied options than asking for the best one.
- Ask the model to list likely openings or phrases first so you can ban the ones you dislike before it writes.
- Instead of "make it better", ask what an expert would do, what raw material they would start from, what methods they would use and who outside the conversation would validate the result.
- A short, explicit list of likes, dislikes and hard rules in persistent instructions changes output style more than one-off feedback.
- The final judge should be real users or data (for example an A/B test), not the model.

## Links

- [How to be more ambitious: a tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) — An Anthropic engineering manager who works on Claude argues for using models more ambitiously along four axes (speed, altitude, depth and range), with worked examples such as preparing a quarterly business review and research suggesting that believing a hard goal is reachable helps people reach it. The newsletter takes from it the rule never to let a model judge its own work.

## Packages and tools

- [Claude](https://claude.ai/) — Anthropic's assistant used for every before-and-after prompt in the issue, including a taste file pasted into profile preferences. · area: ai-llm
- [Claude Code](https://www.anthropic.com/claude-code) — Agentic coding tool the author points at a Git repo of past posts and data so prompts can draw on real numbers. · area: ai-llm
- [ChatGPT](https://chatgpt.com/) — OpenAI's assistant, named as giving the same average answer as other models. · area: ai-llm
- [Gemini](https://gemini.google.com/) — Google's assistant, named in the same comparison. · area: ai-llm
- [Grok](https://grok.com/) — xAI's assistant, named in the same comparison. · area: ai-llm

## Worth learning next

- Apply the "opinion first, then ask for counter-arguments" pattern to design reviews or architecture decisions with an LLM to reduce sycophantic agreement.
- Read about sycophancy in LLMs and how evals detect it, for when you build LLM features that give users feedback.

## Source

- Issue on the web: https://ruben.substack.com/p/taste
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a142b03fdd117a7)
