---
title: "Anthropic and Elon Musk cornered Sam Altman this week"
source: "The New Stack"
date: 2026-05-09
topic: ai-engineering
tags: [ai-industry, ai-infrastructure, claude-code, context-window, kubernetes, weekly-digest]
link: "https://info.thenewstack.io/tns-weekly-update-519"
gmail_thread: "19e0cd6375169717"
---

## Summary

The New Stack's Saturday issue 519 leads with Matt Burns arguing that the AI race has become a fight over compute: Anthropic rented the whole of SpaceX/xAI's Colossus 1 facility in Memphis (about 220,000 Nvidia GPUs), which let it double Claude Code's power-user limits, while Musk and Altman faced off in court over OpenAI's for-profit conversion. The rest of the issue covers Microsoft managing thousands of Kubernetes clusters with Fleet Manager and Cilium Cluster Mesh, new Codex features tested on a real Python codebase, Subquadratic's 12-million-token context model, the 2026 State of Open Source report, and multimodal video search with Vespa and CLIP.

## Key takeaways

- Compute access, not model quality alone, now decides capacity: Anthropic's Colossus 1 lease translated directly into higher Claude Code and API rate limits for users.
- Former rivals partner when the shared constraint is GPUs; Musk renting xAI's training cluster to Anthropic shows compute has become a tradable commodity between labs.
- Fleet-level Kubernetes at Microsoft relies on Azure Kubernetes Fleet Manager for policy and placement plus Cilium Cluster Mesh for cross-cluster networking, so thousands of clusters run without manual intervention.
- Codex now has computer use, an in-app browser and PR reviews; the reviewer found it the closest Claude Code competitor so far on real bug fixes.
- Subquadratic claims a 12M-token window with a non-quadratic attention design that beats GPT-5.5 on retrieval benchmarks; independent verification is still pending.
- Quote of the week: bigger limits shift teams from careful prompt budgeting to longer reasoning and larger tasks.

## Links

- [How Anthropic and Elon Musk cornered Sam Altman this week](https://thenewstack.io/?p=22822595) — Matt Burns's lead essay on the compute race and the Musk v. Altman trial. (not read: fetch limit)
- [Anthropic's SpaceX deal and higher Claude limits](https://thenewstack.io/anthropic-spacex-claude-limits/) — Report on Anthropic leasing all of Colossus 1's capacity and raising Claude Code limits. (not read: fetch limit)
- I thought Elon hated Anthropic (Alex Wilhelm, Cautious Optimism) — Commentary on why Musk would rent capacity to a lab he has criticised. (not read: link not resolved)
- [How Microsoft is governing thousands of Kubernetes clusters without manual intervention](https://thenewstack.io/?p=22821811) — Makers podcast with Microsoft's Stephane Erbrech on Fleet Manager and Cilium Cluster Mesh. (not read: fetch limit)
- [The introverts' edge: How AI is leveling the developer floor](https://thenewstack.io/?p=22822309) — How coding assistants change the way junior developers learn and get ahead. (not read: fetch limit)
- [I tested the new OpenAI Codex features on a real Python codebase](https://thenewstack.io/?p=22822363) — Hands-on with Codex computer use, in-app browser and PR review on HTTPie bugs. (not read: fetch limit)
- [The context window has been shattered: Subquadratic debuts a 12-million-token window](https://thenewstack.io/subquadratic-12-million-context-window/) — Launch of a long-context architecture claimed to beat GPT-5.5 on retrieval. (not read: fetch limit)
- [What the 2026 State of Open Source report reveals about digital autonomy](https://thenewstack.io/open-source-digital-autonomy/) — Report findings on vendor independence versus maintenance and security burden. (not read: fetch limit)
- [How to find and unlock the data hidden within videos](https://thenewstack.io/?p=22820942) — Tutorial on hybrid search over video using Vespa and CLIP for preprocessing and multimodal retrieval. (not read: fetch limit)
- LeetCode roadmap (roadmap.sh) — A sequenced guide to interview problems by data structure and pattern instead of random grinding. (not read: link not resolved)

## Packages and tools

- [Claude Code](https://github.com/anthropics/claude-code) — Anthropic's coding agent; power-user limits doubled after the Colossus deal. · area: ai-llm
- [OpenAI Codex](https://github.com/openai/codex) — OpenAI's coding agent, now with computer use, an in-app browser and PR reviews. · area: ai-llm
- [Azure Kubernetes Fleet Manager](https://azure.microsoft.com/en-us/products/kubernetes-fleet-manager) — Manages policy, updates and workload placement across many AKS clusters. · area: devops-infra
- [Cilium](https://github.com/cilium/cilium) — eBPF networking for Kubernetes; Cluster Mesh links pods and services across clusters. · area: devops-infra
- [Vespa](https://github.com/vespa-engine/vespa) — Search and ranking engine with vector and tensor support, used for video retrieval. · area: databases-orms
- [CLIP](https://github.com/openai/CLIP) — OpenAI's image-text embedding model, used to embed video frames. · area: ai-llm
- [HTTPie](https://github.com/httpie/cli) — Command-line HTTP client, the test codebase for the Codex review. · area: cli-terminal

## Worth learning next

- Multi-cluster Kubernetes networking: Cilium Cluster Mesh versus service mesh approaches.
- How long-context models change RAG design, and when retrieval still wins on cost.

## Source

- Issue on the web: https://info.thenewstack.io/tns-weekly-update-519
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e0cd6375169717)
