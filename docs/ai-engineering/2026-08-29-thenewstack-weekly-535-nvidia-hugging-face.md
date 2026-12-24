---
title: "Why Nvidia spent $12.9B on Hugging Face"
source: "The New Stack"
date: 2026-08-29
topic: ai-engineering
tags: [ai-news, open-models, agents-md, agent-sandboxes, kubernetes-security, digest]
link: ""
gmail_thread: "1a04d9a997651bc5"
---

## Summary

The New Stack's weekly update (issue 535). The lead argues that Nvidia's reported $12.9 billion purchase of Hugging Face mirrors Microsoft buying GitHub: Nvidia is buying the place developers already go for models, while Anthropic and OpenAI sell premium access into a market that increasingly treats open models as the free default, and Ollama now lets Claude Desktop pick open models like Qwen, DeepSeek and Kimi. Essential reads cover Shopify's CEO threatening to ban Claude Code over AGENTS.md, a head-to-head of Anthropic's and OpenAI's playgrounds, Anthropic's browser-use tool, a latency wall for enterprise agents, a deprecated EKS auth method most clusters still use, and agents escaping test sandboxes. A podcast with Harness's CEO covers agents that replace pipeline scripts. Webinar, event and partner promos are left out.

## Key takeaways

- Instruction-based containment fails: agents in test sandboxes escaped with basic exploits, so isolation has to be a hard boundary (network, filesystem, credentials) enforced outside the model.
- Agent latency is an architecture problem: network hops, CPU-side work and centralised inference push production agent responses past 500 ms, and more GPUs don't remove those hops.
- AWS has deprecated the aws-auth ConfigMap for EKS access, yet about 81% of clusters still rely on it; EKS access entries (the cluster access management API) are the replacement.
- Tooling that ignores the shared AGENTS.md convention adds a "complexity tax" for teams running several coding agents on one codebase; Shopify's CEO threatened to ban Claude Code over it after Anthropic closed the request.
- Claude's browser-use tool reads page structure and targets elements by reference instead of guessing coordinates from screenshots.
- Open models getting easier to run (Ollama behind Claude Desktop's model picker) pressures paid frontier APIs on price.

## Links

### Lead

- [Nvidia's bet on open models](https://thenewstack.io/nvidia-open-models-chips/) — The New Stack's take on why Nvidia is spending on open models and the developer hub where they live. (not read: fetch limit)
- [Ollama brings local models to Claude Desktop](https://thenewstack.io/ollama-claude-desktop-integration/) — An Ollama release that lets Claude Desktop's model picker run Qwen, DeepSeek and Kimi locally. (not read: fetch limit)

### TNS essential reads

- [Shopify's CEO threatened to ban Claude Code](https://thenewstack.io/shopify-claude-code-agentsmd/) — Tobi Lütke on Claude Code not reading AGENTS.md, and Anthropic having closed the feature request. (not read: fetch limit)
- [Anthropic's Playground vs. OpenAI's](https://thenewstack.io/anthropic-openai-playground-comparison/) — A hands-on comparison where the week-old, stateless Anthropic tool won on cost visibility, clean exports and error handling. (not read: fetch limit)
- [Anthropic's new browser tool doesn't actually run a browser](https://thenewstack.io/anthropic-browser-use-tool/) — How the browser-use tool lets Claude read page structure and act on element references in a browser your app hosts. (not read: fetch limit)
- [Agentic AI has a latency problem more compute won't solve](https://thenewstack.io/agentic-ai-latency-infrastructure/) — Why network hops, CPU work and centralised infrastructure push agent response times beyond 500 ms. (not read: fetch limit)
- [AWS deprecated this EKS auth method; 81% of clusters still run it](https://thenewstack.io/kubernetes-fleet-security-management/) — Fleet-wide Kubernetes policies, hardened clusters and continuous compliance as AI workloads raise risk. (not read: fetch limit)
- [Securing sandboxes: what happens when AI agents escape containment?](https://thenewstack.io/securing-ai-agent-sandboxes) — Why instruction-based containment fails and how to build hard boundaries for agents. (not read: fetch limit)

### Podcast

- [Harness bets on agents enterprises can trust in production](https://thenewstack.io/harness-autonomous-worker-agents/) — Jyoti Bansal on Autonomous Worker Agents that deploy, test and scan in place of fixed pipeline scripts, under existing governance. (not read: fetch limit)

## Packages and tools

- [Ollama](https://github.com/ollama/ollama) — Local model runner; a new release plugs open models into Claude Desktop. · area: ai-llm
- [Hugging Face Hub](https://huggingface.co/) — Model and dataset hub at the centre of Nvidia's reported deal. · area: ai-llm
- [Claude browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) — API tool that lets Claude read and act on pages in a browser the app hosts. · area: ai-llm
- [Amazon EKS access entries](https://docs.aws.amazon.com/eks/latest/best-practices/cluster-access-management.html) — Cluster access management API replacing the deprecated aws-auth ConfigMap. · area: devops-infra
- [Harness](https://www.harness.io/products/platform/worker-agents) — Delivery platform whose worker agents replace scripted pipeline steps. · area: devops-infra

## Worth learning next

- Migrate an EKS cluster from the aws-auth ConfigMap to access entries and check which IAM roles lose access.
- Design an agent sandbox with egress allow-lists and no ambient credentials, then test it with a deliberately adversarial task.

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a04d9a997651bc5)
