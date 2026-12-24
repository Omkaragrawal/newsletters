---
title: "Google is at War with Itself"
source: "Artificial Intelligence Made Simple"
date: 2026-08-17
topic: business-strategy
tags: [google, gemini, org-design, incentives, benchmarks, tpu]
link: "https://www.artificialintelligencemadesimple.com/p/google-is-at-war-with-itself"
gmail_thread: "1a010f09a067a202"
---

## Summary

Devansh argues that Google's recent senior exits, the slipped Gemini 3.5 Pro and the leadership reshuffle at DeepMind all come from one cause: DeepMind, Google Cloud, Android and Workspace pursue different goals and compete for products and TPU capacity. He walks through case studies where Google failed to compound its own advantages (fragmented coding agents now merged into Antigravity, a viral Workspace CLI whose author was fired, buried multimodal embeddings, TPUs kept hard to adopt). He then explains why the incentives favour benchmark wins over reliable agent behaviour, and why the same incentives drive out high-agency builders. The new consolidation around Cloud and Koray Kavukcuoglu could help if it aligns teams without turning them into a committee.

## Key takeaways

- Compounding beats parallel effort: OpenAI runs one Codex engine across CLI, IDE, web and cloud, so every context or tool-use fix lands everywhere, while Google's Cloud, DeepMind and Android teams built competing coding tools and only later merged Gemini CLI and Code Assist into Antigravity.
- Benchmarks are political currency in a large org: they give a team autonomy (no cross-team dependencies) and legibility (easy wins to show management). Reliable agents need messy cross-team work on tool schemas, permissions and state across many steps, so the incentives pull away from it.
- For an enterprise cloud, "good enough at a low price" beats "best on the leaderboard": Cloud wants intelligence per dollar and clean BigQuery and IAM integration, and will happily resell Claude on Vertex AI; DeepMind optimises for frontier capability.
- Access decides adoption: Cloud TPUs were sold externally from 2018, but the TPU team sat outside Cloud until 2022 and PyTorch support lagged JAX/XLA, so developers paid NVIDIA's premium. NVIDIA's data-center revenue last quarter was $75.2B versus $24.8B for all of Google Cloud.
- A feature buried in a console is a feature nobody uses: Vertex AI had video embeddings by early 2024, but poor docs, setup friction and no SDK integration meant few knew about them.
- Talent loop: all eight Transformer paper authors left; Noam Shazeer left, was brought back through a $2.7B deal and then left again. Firing internal builders who ship ahead of process selects for people comfortable with bureaucracy.

## Links

- [Most Important AI Updates of the week, Feb 16-22 2026](https://www.artificialintelligencemadesimple.com/p/most-important-ai-updates-of-the-175) — Earlier livestream notes arguing that Gemini 3.1 Pro's benchmark gains reflected over-optimisation, while Anthropic's 4.6 models with large context windows were built for agentic work; also covers GPT-5.3 Codex and Codex-Spark on Cerebras.
- [Inside Google's Gemini delay: coding stumbles, clashing teams, frustrated engineers](https://www.latimes.com/business/story/2026-07-17/inside-googles-gemini-delay-coding-stumbles-clashing-teams-frustrated-engineers) — Report that competing factions in Cloud, DeepMind and Android were each building AI coding tools, slowing Google's push into AI coding. (not read: failed)
- [Justin Poehnelt on the Workspace CLI](https://x.com/JPoehnelt/status/2069482265953087602) — Post from the engineer whose open-source Workspace CLI for humans and agents topped Hacker News before he was let go. (not read: failed)
- [Google finds its place in the AI battle for the enterprise](https://www.reuters.com/technology/artificial-intelligence/google-finds-its-place-ai-battle-enterprise-2026-04-22/) — Thomas Kurian positioning Google Cloud as a neutral multi-model platform that also sells rival models. (not read: failed)
- [Google's AI efforts marred by turf disputes](https://www.theinformation.com/articles/googles-ai-efforts-marred-by-turf-disputes) — How AI Studio moved back and forth between Cloud and DeepMind. (not read: paywall)
- [Inside the Google executive moves that led to its big AI reshuffle](https://www.reuters.com/world/inside-google-executive-moves-that-led-its-big-ai-reshuffle-2026-08-12/) — Cloud executives welcomed Koray Kavukcuoglu taking operational control of DeepMind as a product-focused leader. (not read: failed)
- [The AI Industry is Going Through a Massive Correction](https://www.artificialintelligencemadesimple.com/p/the-ai-industry-is-going-through) — June 2026 recap: markets started testing AI claims, labs moved towards IPOs, credit markets priced the build-out's financing gap, and buyers began metering agent costs and moving volume work to cheaper open-weight models.
- [@ in Gemini for Drive doesn't work](https://support.google.com/drive/thread/283004311/in-gemini-for-drive-doesn-t-work?hl=en) — A 2024 help-forum report that Gemini for Drive's @ file mention didn't work; no replies shown.
- [Gemini unable to access Google Drive files](https://support.google.com/gemini/thread/435901151/gemini-unable-to-access-google-drive-files?hl=en) — A 2026 help-forum thread reporting Gemini could not reach the user's Drive files; details not visible on the page.
- [Is Gemini integration in Google Workspace as bad?](https://www.reddit.com/r/googleworkspace/comments/1oxb74x/is_gemini_integration_in_google_workspace_as_bad/) — A 2025 user thread complaining about Gemini inside Workspace. (not read: failed)
- [Gemini integration in BigQuery is underwhelming](https://www.reddit.com/r/googlecloud/comments/1c1ljkg/gemini_integration_in_bigquery_is_underwhelming/) — A 2024 user thread on weak Gemini help in BigQuery. (not read: failed)
- [Gemini in BigQuery overview](https://docs.cloud.google.com/bigquery/docs/gemini-overview) — Google's docs for AI help in BigQuery (insights, data chat, SQL and Python generation, pipelines), with an explicit warning that output can look plausible but be wrong and must be checked.
- [Gemini in Google Cloud is not good](https://www.reddit.com/r/googlecloud/comments/1c7avma/gemini_in_google_cloud_is_not_good/) — A 2024 user thread about Gemini producing failing gcloud commands. (not read: failed)
- [Gemini Code Assist is a mess](https://www.reddit.com/r/googlecloud/comments/1n1o4km/gemini_code_assist_is_a_mess/) — A 2025 user thread criticising Gemini Code Assist. (not read: failed)
- [A brief history of Google's TPUs](https://cloud.google.com/transform/ai-specialized-chips-tpu-history-gen-ai) — Google started TPUs around 2014, deployed v1 internally in 2015, moved through v2 to v4 pods with liquid cooling and optical switches to sixth-gen Trillium (2024), and opened Cloud TPUs to customers in early 2018.
- [NVIDIA Q1 fiscal 2027 results](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000051/q1fy27pr.htm) — NVIDIA reported $81.6B revenue, $75.2B of it from Data Center.
- [Alphabet Q2 2026 results](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000066/googexhibit991q22026.htm) — Alphabet revenue was $119.8B (up 24%), with Google Cloud at $24.8B (up 82%).

## Packages and tools

- [Gemini CLI](https://github.com/google-gemini/gemini-cli) — Google's terminal coding agent, being folded into Antigravity. · area: ai-llm
- [Google Antigravity](https://antigravity.google/) — Google's agentic coding platform that now absorbs Gemini CLI and Code Assist. · area: ai-llm
- [Codex](https://github.com/openai/codex) — OpenAI's coding agent, one engine across CLI, IDE, web and cloud. · area: ai-llm
- [JAX](https://github.com/jax-ml/jax) — Google's array and ML framework that TPUs were first built around. · area: ai-llm

## Worth exploring next

- How platform teams avoid duplicate internal tools: one shared engine with several front ends, and who owns the roadmap.
- Why agent reliability across many tool calls is a different target from benchmark scores, and how to evaluate it for your own agents.

## Source

- Issue on the web: https://www.artificialintelligencemadesimple.com/p/google-is-at-war-with-itself
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a010f09a067a202)
