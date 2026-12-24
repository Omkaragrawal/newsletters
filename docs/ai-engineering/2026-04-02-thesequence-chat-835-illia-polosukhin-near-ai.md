---
title: "The Sequence Chat #835: Illia Polosukhin on NEAR AI, Authoring the Transformer Paper and Decentralized and Private AI"
source: "TheSequence"
date: 2026-04-02
topic: ai-engineering
tags: [confidential-ai, tee, agent-harness, agentic-commerce, transformers, interview]
link: "https://thesequence.substack.com/p/the-sequence-chat-835-illia-polosukhin"
gmail_thread: "19d4de3003092359"
---

## Summary

Interview with Illia Polosukhin, a co-author of "Attention Is All You Need" who left Google to found NEAR (first an NLP startup, then the NEAR blockchain, now NEAR AI). He talks about what surprised him about transformers, what works in decentralized AI, why trusted execution environments are the only practical base for private AI today, confidential inference that protects both model weights and user data, "intents" as a declarative primitive for cross-chain and agent commerce, and why the agent harness matters as much as the model.

## Key takeaways

- For private AI today, TEEs (trusted execution environments) are the only workable option; fully homomorphic encryption is far too slow and will stay so for a while. NEAR adds MPC for key generation so keys don't depend on one machine or vendor and users hold their own keys.
- Confidential inference can host closed-weight models so that neither the hardware provider nor the user sees the weights, while the model owner never sees user data; confidential multi-node training waits on newer NVIDIA hardware.
- In decentralized AI, data collection and pooling inference compute work now; distributed training across clusters struggles mostly because users just want the best model, not one trained in a distributed way.
- The harness is as important as the model: changing only how a smaller model edits files reportedly improved its coding results about tenfold.
- An "intent" declares a desired outcome with constraints and is matched to whoever can fulfil it; NEAR extends this from cross-chain swaps to an agent market where natural-language requests are matched to agents.
- His view on training: scale of data and compute is still the main lever, but he expects new procedures beyond next-token prediction (as GRPO hinted), framed as a credit-assignment problem.
- Contrarian predictions: governments will propose nationalizing AI labs, and within a year agents will be paying for global trade with stablecoins.

## Links

- [The Sequence Chat #835](https://thesequence.substack.com/p/the-sequence-chat-835-illia-polosukhin) — The full interview; summary from the mail. (not read: fetch limit)
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — The 2017 transformer paper Polosukhin co-authored, replacing recurrent sequence models with self-attention for translation. (not read: fetch limit)

## Packages and tools

- [NEAR AI](https://near.ai) — NEAR's AI platform offering confidential inference in TEEs (NEAR AI Cloud) and agent products · area: ai-llm

## Worth learning next

- How TEEs (Intel TDX, AMD SEV-SNP, NVIDIA confidential computing) and remote attestation work for inference serving.
- Agent harness design: tool interfaces and file-editing formats and their effect on model accuracy.

## Source

- Issue on the web: https://thesequence.substack.com/p/the-sequence-chat-835-illia-polosukhin
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d4de3003092359)
