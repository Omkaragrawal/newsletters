---
title: "How OpenAI Made Chip Design 3× Faster [Guest]"
source: "Artificial Intelligence Made Simple"
date: 2026-09-02
topic: ai-engineering
tags: [gpu, inference, ai-coding, open-source, case-study]
link: "https://www.artificialintelligencemadesimple.com/p/how-openai-made-chip-design-3-faster"
gmail_thread: "1a05e8638f09d50e"
---

## Summary

A guest post on how OpenAI's first custom chip, the Jalapeño inference ASIC on TSMC N3, went from initial RTL to tapeout in nine months instead of the usual 24 or more. It traces the approach through the career of OpenAI's hardware lead: high-level synthesis on Google's Argos video chip, a 2025 keynote describing an AI-and-human "propose, measure, optimise" design loop, ML placement (AlphaChip) and coverage prediction (Design2Vec), and finally Codex plus Google's open-source XLS toolchain on Jalapeño. It ends by asking how far AI can compress hardware design cycles and who will own that tooling.

## Key takeaways

- Treat the bottleneck as process, not physics: Argos's C++ high-level synthesis flow cut code to write by 5 to 10x, sped up testing by many orders of magnitude over RTL simulation and turned week-long bug hunts into same-day fixes.
- The pace of a chip project is set by whichever of verification and physical design is slower; ML tools that predict coverage in seconds (Design2Vec) or place blocks (AlphaChip) attack those two branches.
- On Jalapeño, internal models searched implementations in XLS against measured power, performance and area and beat a hand-optimised BF16 multiplier by 56%, with major changes landing right up to RTL freeze.
- Faster hardware cycles lower the cost of betting wrong on a workload: GPUs can find the next important workload and custom chips can follow, which points to more heterogeneous computing.
- Frontier model releases moved to roughly four weeks apart by early 2026, while chips took one to two years, so hardware had become the limit on AI progress.
- The loop closes: Codex helped design Jalapeño, and by May 2026 Codex was running on it.

## Links

- [How OpenAI Made Chip Design 3× Faster](https://www.artificialintelligencemadesimple.com/p/how-openai-made-chip-design-3-faster) — The post on the web. Its references (the Jalapeño Hot Chips 2026 talk, the Argos paper and its Hot Chips 33 talk, the SNUG 2025 keynote, the 2021 Nature placement paper, Ricursive Intelligence, the XLS GitHub repo, the optical neural chip paper) are tracking redirects that could not be resolved (not read: from issue text).

## Packages and tools

- [XLS](https://github.com/google/xls) — Google's open-source high-level hardware synthesis toolchain (DSLX language compiled to Verilog, LLVM-based JIT simulation), used for Jalapeño's AI-searched blocks · area: build-tooling
- [Yosys](https://github.com/YosysHQ/yosys) — Open-source logic synthesis suite on XLS's open flow · area: build-tooling
- [OpenROAD](https://github.com/The-OpenROAD-Project/OpenROAD) — Open-source RTL-to-GDS physical design flow for open process kits · area: build-tooling
- [OpenAI Codex](https://openai.com/codex) — Coding agent used to speed up Jalapeño design and verification · area: ai-llm

## Worth learning next

- Why inference and agentic workloads need different hardware trade-offs (memory bandwidth, latency) than training.
- The AI "propose, measure, optimise" loop applied to backend performance work: let an agent try variants against a benchmark harness.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/how-openai-made-chip-design-3-faster
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a05e8638f09d50e)
