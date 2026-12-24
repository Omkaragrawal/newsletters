---
title: "[GUIDE] elevenlabs scribe v2"
source: "Staying Ahead"
date: 2026-02-10
topic: ai-engineering
tags: [speech-to-text, voice-agents, ai-tools, ai-news]
link: "https://www.stayingahead.com/p/elevenlabs-scribe-v2"
gmail_thread: "19c4776388c88a30"
---

## Summary

A hands-on test of ElevenLabs' Scribe v2 speech-to-text model, which comes as a Batch model for recordings and a Realtime model (under 150 ms latency) for voice agents and captions. The author ran four tests on the batch model: a cold start on the last 12 minutes of an hour-long podcast, filler and hesitation handling, keyterm prompting with technical vocabulary, and English/Spanish code-switching. The verdict is that it held up on long, messy real audio, and that it is built for verbatim transcripts rather than intent summaries.

## Key takeaways

- Keyterm prompting (up to 100 terms) biases recognition toward listed words only when they are actually spoken: "PostgreSQL" and "PgBoss" came out right, while listed terms the speaker never said were not hallucinated in, a common failure of Whisper-style custom vocabularies.
- Scribe v2 keeps fillers, stutters and false starts and tags non-speech events like laughter ("dynamic audio tagging"), which matters when the transcript is a record, not a readable summary.
- Testing on a mid-conversation clip with no prior context is a quick way to check cold-start accuracy of a transcription model.
- Auto language detection followed mid-sentence English/Spanish switching, including hybrid words, without configuration.
- Transcription is splitting into two products: verbatim "accuracy as infrastructure" transcripts that other tools build on, and intent-level summaries.

## Links

### News

- [Meta AI readies Avocado, Manus agent and OpenClaw integration](https://www.testingcatalog.com/meta-ai-redies-avacado-manus-agent-and-openclaw-integration/) — Code and UI traces suggest Meta AI is preparing new Avocado models, app connectors, a Manus-style browser agent, scheduled tasks, voice agents and a bring-your-own-key OpenClaw integration; timing is unclear.
- [Reddit looks to AI search as its next big opportunity](https://techcrunch.com/2026/02/05/reddit-looks-to-ai-search-as-its-next-big-opportunity/) — Reddit plans to merge AI answers with classic search; weekly searchers rose 30% to 80 million, Reddit Answers hit 15 million weekly users, and data-licensing revenue reached $140 million in 2025.
- [ByteDance launches new AI video generation tool](https://www.socialmediatoday.com/news/bytedance-launches-impressive-new-ai-video-generation-tool/811776/) — Seedance 2.0 is in beta on ByteDance's Jimeng platform with more lifelike motion than many rivals, and may later reach TikTok.

## Packages and tools

- [ElevenLabs Scribe](https://elevenlabs.io/speech-to-text) — Speech-to-text API with batch and realtime models, keyterm prompting and audio event tagging (the page now lists Scribe v3, with about 27% fewer word errors than v2). · area: ai-llm
- [PgBoss](https://www.npmjs.com/package/pg-boss) — Postgres-backed job queue for Node.js, used as a test keyterm in the transcript. · area: messaging-queues
- [Rivva](https://www.rivva.app/) — AI planner that schedules a day around energy levels, priorities and free time. · area: utilities
- [Q2Q](https://www.tryq2q.com/) — AI deal-sourcing platform for private equity teams. · area: utilities
- [Hex (security)](https://hex.co/) — Described as an AI tool that probes systems for vulnerabilities before attackers do; the domain now redirects elsewhere. · area: security

## Worth learning next

- Building a voice agent pipeline: realtime STT, an LLM turn, and TTS, and where latency budgets go.
- Custom vocabulary vs contextual biasing in ASR, and how to evaluate word error rate on your own audio.

## Source

- Issue on the web: https://www.stayingahead.com/p/elevenlabs-scribe-v2
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c4776388c88a30)
