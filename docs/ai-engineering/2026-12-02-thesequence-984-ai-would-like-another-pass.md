---
title: "The Sequence Learning Loop - Issue #984: Last Week in AI: The AI Would Like Another Pass"
source: "TheSequence"
date: 2026-12-02
topic: ai-engineering
tags: [ai-news, looped-models, formal-verification, ai-security, test-time-compute]
link: "https://thesequence.substack.com/p/the-sequence-learning-loop-issue-ec6"
gmail_thread: "1a236a69b5fbf931"
---

## Summary

A weekly AI roundup framed around "what happens after the model's first idea". Z.ai's GLM-5.4 runs a block of layers twice to refine representations without extra parameters; OpenAI and Cisco's Shirudo tests and deploys temporary shields on running systems between vulnerability discovery and patch; Google DeepMind has agents propose quantum programs together with proofs a formal checker verifies. The detailed analysis is paid; the public part gives the framing and the three sources.

## Key takeaways

- Match the standard of evidence to the job: another internal compute pass, a realistic test on a live system, or a machine-checked proof are different loops with different guarantees.
- Repeating a learned block (looping layers) is a different way to spend compute than writing longer chain-of-thought, and adds no parameters.
- Freeze the specification before agents optimise against it, so they can't "win" by changing the rules or the checker.
- A targeted temporary defence is valuable in the window between finding a vulnerability and shipping the permanent fix.
- Detailed comparisons and numbers: not available (paywall).

## Links

- [GLM-5.4](https://z.ai/blog/glm-5.4) — Z.ai's release post for the model that reruns a block of layers (not read: from issue text).
- [Introducing Shirudo](https://openai.com/index/introducing-shirudo/) — OpenAI and Cisco's tool for testing and deploying temporary protections on running systems while a fix is prepared (not read: from issue text).
- [Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/) — DeepMind's research where agents submit programs plus proofs checked by a formal verifier (not read: from issue text).
- [The Sequence Learning Loop #984](https://thesequence.substack.com/p/the-sequence-learning-loop-issue-ec6) — The issue; analysis beyond the opening is paid (not read: paywall).

## Packages and tools

- [GLM-5.4](https://z.ai/blog/glm-5.4) — Z.ai open model that loops a block of layers to refine representations · area: ai-llm
- [Shirudo](https://openai.com/index/introducing-shirudo/) — OpenAI/Cisco system for temporary, tested shields on live systems before a patch · area: security

## Worth learning next

- Looped/recurrent-depth transformers vs longer reasoning traces.
- Using a fixed, versioned spec or eval as the acceptance gate for agent-produced changes.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-learning-loop-issue-ec6
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a236a69b5fbf931)
