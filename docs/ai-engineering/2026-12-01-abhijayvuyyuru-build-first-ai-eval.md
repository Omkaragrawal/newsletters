---
title: "How To Build Your First AI Eval (Complete Guide With Prompts)"
source: "Abhijay's AI Action Letter"
date: 2026-12-01
topic: ai-engineering
tags: [evals, agent-evals, llm-as-judge, prompt-design, portfolio]
link: "https://abhijayvuyyuru.substack.com/p/how-to-build-your-first-ai-eval-complete"
gmail_thread: "1a22f372ecbb2fd1"
---

## Summary

A hands-on walkthrough (written in partnership with CoreWeave) that builds a tiny IT help-desk routing agent and its first eval. The agent reads a ticket and answers ACCESS, HARDWARE or CLARIFY; four test cases with expected routes are scored by exact match, and two prompt versions are compared side by side. It then shows how to set up an LLM judge tag in CoreWeave Agent Lens and check the judge itself against hand-labelled turns. The argument: being able to measure an agent matters more on a resume than "prompting".

## Key takeaways

- Write the test cases before running the agent: a few inputs with the expected outcome each, scored by a one-line rule (route equals expected route).
- Keep the "hard" cases: a vague ticket ("It stopped working") and an out-of-scope one (booking a flight) catch an agent that guesses instead of asking.
- Add an explicit fallback route (CLARIFY) to the prompt; a v1 prompt with only two labels can't pass vague or off-topic inputs.
- Rerun every case after each prompt change, because a fix for one case can break another.
- Use temperature 0 and a small max-token budget for classification-style agents so results are repeatable.
- When using an LLM judge, test the judge: label a known pass and a known fail and check the judge agrees ("Pass" in alignment means the judge matched your label, not that the agent was right).
- Eval cases can be written by PMs or designers, not only by the engineer building the agent.

## Links

- [How To Build Your First AI Eval](https://abhijayvuyyuru.substack.com/p/how-to-build-your-first-ai-eval-complete) — The post itself: setup, the four cases, the full Python script and the Agent Lens judge steps.
- CoreWeave Forge, Serverless Inference, API key, Agent Lens tracing, conversations, custom tags and Alignment docs — vendor setup pages the walkthrough points to (not read: from issue text; the email only had redirect links).

## Packages and tools

- [coreweave (Python SDK)](https://pypi.org/project/coreweave/) — CoreWeave SDK installed with the `openai` extra; provides the Agent Lens tracing used to log conversations, turns and tool spans · area: ai-llm
- [openai (Python)](https://pypi.org/project/openai/) — OpenAI-compatible client used to call the inference endpoint · area: ai-llm
- [Llama 3.1 8B Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) — Small open model used as the routing agent · area: ai-llm

## Worth learning next

- Building a regression eval suite for an LLM feature in a Node.js backend (golden cases in CI).
- Calibrating LLM-as-judge against human labels before trusting it.

## Source

- Issue on the web: https://abhijayvuyyuru.substack.com/p/how-to-build-your-first-ai-eval-complete
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22f372ecbb2fd1)
