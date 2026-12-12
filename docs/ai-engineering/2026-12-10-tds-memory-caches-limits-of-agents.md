---
title: "Memory, Caches, and the Limits of Agents"
source: "Towards Data Science"
date: 2026-12-10
topic: ai-engineering
tags: [agents, agent-memory, prompt-caching, speculative-decoding, gpu]
link: ""
gmail_thread: "1a2604321c8f84da"
---

## Summary
A TDS "The Variable" digest framed around the shift from "tokenmaxxing" to cost-aware, outcome-focused AI work. Three highlighted pieces: short-term agent memory (trimming vs. summarizing long conversations with the OpenAI API); why speculative decoding sped up tool calls on a laptop but slowed replayed agent steps; and co-locating LLM inference with training on shared GPUs using NVIDIA MPS. Most-read items include a QLoRA fine-tune of a 27B model on a single 24 GB GPU and a comparison showing how much a coding harness shapes model results.

## Key takeaways
- Agents forget follow-ups because each call is stateless. Pick trimming (drop old turns) or summarization (compress them) based on how much earlier detail later turns need.
- Speculative decoding gave up to 1.7x faster JSON, code and tool-call generation, yet replayed agent steps ran 6% slower, because agent loops are dominated by prefill. Add a prompt cache before a draft model.
- NVIDIA MPS lets a self-hosted LLM share GPUs with training at a measurable cost: about 1.8x slower first tokens and 12.9% less training throughput.
- QLoRA plus gradient checkpointing and loss chunking can fit a 27B fine-tune into 24 GiB.
- The same model scored very differently in different agent harnesses. The harness is part of what you evaluate.

## Links

### Highlights

- [Trimming vs. Summarization for Long AI Agent Chats, Explained](https://towardsdatascience.com/ai-agent-memory-explained-trimming-vs-summarization-with-the-openai-api/) — Builds short-term memory for an agent in plain Python with the OpenAI Responses API and compares trimming, which is cheap but can drop early facts such as a user's name, with summarising, which keeps facts at the cost of an extra call and some distortion; neither survives past one session.
- [Agent Steps Spent 77% of Their Time in Prefill, So Speculative Decoding Made Them Slower](https://towardsdatascience.com/speculative-decoding-makes-tool-calls-faster-agents-need-a-cache/) — On an Apple laptop with llama.cpp, a draft model sped up code, JSON and single tool calls by 1.4 to 1.7 times, but uncached agent steps ran about 6% slower because prefill dominated; with prompt caching on they became about 10% faster.
- [Sharing GPUs With NVIDIA MPS Cut Training Only 12.9%. LLM Latency Rose 2.4x.](https://towardsdatascience.com/co-locate-llm-inference-and-training-on-shared-gpus-with-nvidia-mps/) — Compares NVIDIA's GPU-sharing options and tests running a self-hosted LLM and a training job together under MPS, measuring how much each side slows down.

### More stories

- [Inside Its Own Tool, Gemini 4 Neon Jumped to 39% While GPT-6.2 Sol Fell to 8.3%](https://towardsdatascience.com/gpt-62-sol-vs-gemini-4-neon-for-coding-in-codex-and-antigravity/) — On a neutral harness the two models scored about the same (12.8% and 11.6%), but inside their own tools, Antigravity and Codex, the gap became huge, so the harness matters as much as the model.
- [The AI Video Detector That Got 18 More Answers Right Missed Twice as Many Audio Fakes](https://towardsdatascience.com/a-more-accurate-ai-video-detector-missed-twice-as-many-audio-fakes/) — A newer detector had better overall accuracy yet missed more generated clips, and the post shows how the cost of a missed fake and the share of fakes decide which model to prefer.
- [Working Blender Scripts Jumped From 42 to 85 After QLoRA on One 4090](https://towardsdatascience.com/qlora-fine-tuning-on-one-rtx-4090-doubled-qwens-working-blender-scripts/) — Fine-tunes a 4-bit 27B Qwen model on one 24 GiB GPU with QLoRA, gradient checkpointing and loss chunking, using 2,000 generated examples, and doubles the share of Blender scripts that run.
- [Quantum Algorithms Live Across Hardware, Circuits, and Data Encoding](https://towardsdatascience.com/the-quantum-computing-stack-explained/) — Walks up the quantum computing stack from qubit hardware and error correction to circuits, data encoding and algorithms, with where quantum methods might beat classical ones.
- [SARIMAX Overestimated Traffic on 326 of 364 Days. A Weekday Average Did Better.](https://towardsdatascience.com/why-a-weekday-average-beat-sarimax-on-bucketheads-wikipedia-traffic/) — Forecasts daily views of one Wikipedia page and finds a plain weekday average beat SARIMAX and LightGBM, while pretrained models such as TimesFM and Chronos-2 did better still.
- [Mapping and Clustering 11 Years of Global Earthquakes in Python with DBSCAN](https://towardsdatascience.com/how-to-map-usgs-earthquake-data-from-2015-to-2025-in-python/) — Cleans USGS earthquake data with Pandas, maps it with Cartopy and Folium, clusters it with DBSCAN and looks for anomalies and trends.
- [A Brand VECM Without a Drain Overstated 5-Year ROI by 2 to 6 Times](https://towardsdatascience.com/bayesian-vecm-for-long-term-brand-effects-explained-and-stress-tested/) — Uses a Bayesian vector error correction model to measure slow, long-term effects of brand spend that marketing mix models miss, and stress-tests it with simulations.
- [A Job Market Pipeline That Asks Gemini for Proof (JobSignal)](https://towardsdatascience.com/a-job-market-pipeline-that-asks-gemini-for-proof-jobsignal/) — Collects data job posts from the Hacker News and RemoteOK APIs into DuckDB, has Gemini extract skills, seniority and location rules with a supporting quote, and models the data with dbt.
- [Federated LoRA Lifted Clinical LLM F1 by Up to 65% Without Pooling Data](https://towardsdatascience.com/federated-learning-for-generative-ai-explained/) — Explains federated learning, where models train on data that never leaves each organisation, and how LoRA, secure aggregation and differential privacy make it practical for generative AI in health and banking.

## Packages and tools

- [OpenAI Python SDK](https://github.com/openai/openai-python) — Client library used for the Responses API memory examples. · area: ai-llm
- [llama.cpp](https://github.com/ggml-org/llama.cpp) — Local LLM inference engine whose llama-server ran the speculative decoding tests. · area: ai-llm
- [MLX](https://github.com/ml-explore/mlx) — Apple's machine learning framework, the second runtime in the speculative decoding tests. · area: ai-llm
- [NVIDIA MPS](https://docs.nvidia.com/deploy/mps/index.html) — Multi-Process Service that lets several processes share one GPU at once. · area: devops-infra
- [Codex](https://openai.com/codex/) — OpenAI's coding agent, one of the two harnesses compared. · area: ai-llm
- [Antigravity](https://antigravity.google/) — Google's agentic coding tool, the other harness. · area: ai-llm
- [Unsloth](https://github.com/unslothai/unsloth) — Fine-tuning toolkit whose 4-bit model files the QLoRA tutorial starts from. · area: ai-llm
- [PEFT](https://github.com/huggingface/peft) — Hugging Face library for LoRA and other parameter-efficient fine-tuning methods. · area: ai-llm
- [statsmodels](https://www.statsmodels.org/) — Python statistics library providing SARIMAX and VECM models. · area: utilities
- [LightGBM](https://github.com/microsoft/LightGBM) — Gradient boosting library tried as a forecaster. · area: utilities
- [TimesFM](https://github.com/google-research/timesfm) — Google's pretrained time-series forecasting model. · area: ai-llm
- [Chronos](https://github.com/amazon-science/chronos-forecasting) — Amazon's pretrained time-series models, including Chronos-2. · area: ai-llm
- [pandas](https://pandas.pydata.org/) — Python data analysis library used to clean the earthquake data. · area: utilities
- [Cartopy](https://scitools.org.uk/cartopy/) — Python library for map projections and static maps. · area: frontend-ui
- [Folium](https://python-visualization.github.io/folium/) — Python wrapper for interactive Leaflet maps. · area: frontend-ui
- [scikit-learn](https://scikit-learn.org/) — Machine learning library providing DBSCAN clustering. · area: utilities
- [DuckDB](https://duckdb.org/) — Embedded analytical database used as JobSignal's warehouse. · area: databases-orms
- [dbt](https://www.getdbt.com/) — SQL transformation tool that cleans, models and snapshots JobSignal's data. · area: databases-orms

## Worth learning next
- Prompt/prefix caching in vLLM and provider APIs
- Conversation memory strategies for agents (sliding window, summaries, retrieval)
- GPU sharing options: MPS vs. MIG vs. time-slicing

## Source

- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2604321c8f84da)
