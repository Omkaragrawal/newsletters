---
title: "LLM Security Basics: The Full Threat Model"
source: "ByteByteGo"
date: 2026-08-03
topic: security
tags: [llm-security, prompt-injection, agent-security, supply-chain-security, threat-modeling]
link: "https://blog.bytebytego.com/p/llm-security-basics-the-full-threat"
gmail_thread: "19fc8458a15916e0"
---

## Summary

ByteByteGo maps the whole attack surface of an LLM application around one
root cause: a model receives instructions and data as one token sequence with
no boundary between them. It walks the OWASP Top 10 for LLM apps as positions
on a pipeline (input, retrieval, model, tools, output, supply chain), argues
that headline model attacks (weight theft, training-data extraction,
poisoning) are mostly bounded, and that real damage concentrates where an
agent combines private data, untrusted content and an outbound channel. It
closes with supply-chain risks in model files and a defence-in-depth posture.

## Key takeaways

- Every LLM vulnerability traces to the missing boundary between instructions and data; unlike SQL, there is no parameterisation for natural language, so any feature that feeds retrieved pages, files, tickets or emails to a model is exposed to indirect prompt injection by design.
- Break the "lethal trifecta": an agent that holds private data, reads untrusted content and can send data out can be steered into exfiltration; cutting the outbound channel or narrowing access is usually cheaper than a better filter (Meta's Agents Rule of Two: at most two of the three without a human).
- EchoLeak (CVE-2025-32711) made Microsoft 365 Copilot leak internal files from one unopened email, passing Microsoft's own injection classifier, so input filtering alone is porous.
- RAG is easy to poison: PoisonedRAG reached 90% success on targeted questions with five malicious passages in a corpus of millions; about 250 poisoned documents backdoored models from 600M to 13B parameters regardless of size.
- Model files are a supply-chain risk: pickle files run code on load (nullifAI hid a reverse shell that evaded Picklescan), and scans of over four million Hugging Face models flagged about 352,000 issues; prefer safe formats such as safetensors and signed models.
- No single guardrail holds: a joint OpenAI, Anthropic and DeepMind study broke twelve published defences with adaptive attacks. Layer it: validate input, keep retrieval sources clean, scope each tool to least privilege, treat model output as untrusted, monitor, and have humans review high-impact actions (CaMeL-style quarantine of retrieved data).

## Links

- [EchoLeak: zero-click prompt injection in a production LLM](https://arxiv.org/abs/2509.10540) — Case study of the Microsoft 365 Copilot zero-click data-exfiltration chain through hidden instructions in an email. (not read: fetch limit)
- [Stealing Part of a Production Language Model](https://arxiv.org/abs/2403.06634) — Paper recovering the final embedding-projection layer and hidden dimension of production OpenAI models for under $20 of API queries. (not read: fetch limit)
- [Extracting Training Data from ChatGPT](https://not-just-memorization.github.io/extracting-training-data-from-chatgpt.html) — The 2023 attack where asking ChatGPT to repeat one word made it emit verbatim training data, including contact details. (not read: fetch limit)
- [A small number of samples can poison LLMs of any size](https://www.anthropic.com/research/small-samples-poison) — Anthropic, UK AISI and Turing Institute study showing about 250 documents backdoor models from 600M to 13B parameters. (not read: fetch limit)
- [PoisonedRAG](https://arxiv.org/abs/2402.07867) — First knowledge-corruption attack on RAG: five injected texts per target question in a database of millions push the model to a chosen wrong answer 90% of the time, and existing defences fall short.
- [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) — The community reference list of LLM application risks, started in 2023 and updated for 2025 as LLMs spread into business systems; the page offers the full document as a download.
- [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) — Simon Willison warns that agents combining private data, untrusted content and external communication can be made to leak data, that guardrails aren't dependable, and that users must avoid combining all three.
- [Malicious ML models discovered on Hugging Face (nullifAI)](https://www.reversinglabs.com/press-releases/reversinglabs-identifies-novel-ml-malware-hosted-on-leading-hugging-face-ai-model-platform) — ReversingLabs on models hiding a reverse shell in compressed pickle files that slipped past Hugging Face's scanner. (not read: fetch limit)
- [Hugging Face model-scanning findings](https://thenextweb.com/news/hugging-face-clawhub-malware-ai-supply-chain) — Report on malware found across AI model hubs and the scale of unsafe models flagged by scanners. (not read: fetch limit)
- [New prompt injection papers: Agents Rule of Two and The Attacker Moves Second](https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/) — Willison on Meta's Rule of Two and the joint lab paper that defeated twelve defences with adaptive attacks. (not read: fetch limit)
- [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) — DeepMind's design that treats the model as untrusted, plans with a privileged component and quarantines retrieved data so it can't trigger sensitive actions. (not read: fetch limit)
- [Agents Rule of Two](https://ai.meta.com/blog/practical-ai-agent-security/) — Meta's guidance that an agent should combine at most two of untrusted input, sensitive access and external action without human review. (not read: fetch limit)
- [CVE-2025-68143 (Anthropic Git MCP server)](https://nvd.nist.gov/vuln/detail/CVE-2025-68143) — One of three 2025 injection-related advisories for the official Git MCP server. (not read: fetch limit)

## Packages and tools

- [Picklescan](https://github.com/mmaitre314/picklescan) — Scanner for malicious Python pickle files, used by Hugging Face; nullifAI evaded it with compression. · area: security
- [safetensors](https://github.com/huggingface/safetensors) — Model weight format that stores tensors without executing code on load. · area: security
- [Git MCP server](https://github.com/modelcontextprotocol/servers) — Anthropic's reference MCP server for Git operations, which received injection CVEs in 2025. · area: ai-llm
- [Microsoft 365 Copilot](https://www.microsoft.com/en-us/microsoft-365/copilot) — Assistant hit by the EchoLeak zero-click injection. · area: ai-llm

## Worth learning next

- Threat-model an LLM feature in a Node.js backend against the pipeline stages, and check whether any agent holds all three trifecta capabilities.
- Least-privilege tool scoping and egress control for agents (allow-listed outbound hosts, read-only credentials).
- Treating model output as untrusted input: validation and sanitisation before it reaches SQL, shells, HTML or webhooks.

## Source

- Issue on the web: https://blog.bytebytego.com/p/llm-security-basics-the-full-threat
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fc8458a15916e0)
