---
title: "Five Principles to Tell If AI Taught You Something"
source: "Hungry Minds"
date: 2026-12-12
topic: engineering-career
tags: [learning, ai-assisted-coding, career-growth, mentoring]
link: "https://hungrymindsdev.substack.com/p/five-principles-to-tell-if-ai-taught"
gmail_thread: "1a266cd72d6417f5"
---

## Summary
Five principles for checking whether AI-assisted work actually left you with understanding, followed by a Q&A with an edtech founder (the Q&A is fairly heavy on course plugs). The core test: close the chat, change something you built, and predict what will break before you run it. The interview argues for internalizing the concepts you reason with during an incident (storage and retrieval, slow or failed network calls) and outsourcing look-up details like config flags and rarely used syntax. It also covers how juniors can build judgment now that AI does the repetitive work that used to teach it.

## Key takeaways
- Five habits: name where your understanding stops, explain without the jargon you just learned, ask to be challenged on one assumption, predict before you run, and retry a varied case from memory the next day.
- Cited research: developers who learned a library with AI scored lower on an unaided quiz minutes later than those who coded by hand.
- When code is cheap, the skills that compound are problem decomposition/specification and verification, followed by architecture.
- To grow juniors, give them the first pass on low-risk bugs before any assistant, and have them write a short design note per feature reviewed by a senior.
- Learn concepts (retrieval, evaluation, failure modes) rather than specific agent frameworks, which churn every few months.
- A credible portfolio signal is depth: trade-offs explained in the README, a write-up of what broke, and being able to say what AI did and how you checked it.

## Links

- [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills) — A randomised trial in which 52 developers learned a new Python library with or without AI help. The AI group finished faster but scored lower on a quiz straight afterwards (about 50% against 67%), with the biggest gap on debugging, except for people who used AI to explain rather than to write the code.
- [AI Tutoring Outperforms Active Learning](https://scale.stanford.edu/ai/repository/ai-tutoring-outperforms-active-learning) — A Harvard college physics study, listed in Stanford's SCALE repository, in which students taught by an AI tutor built on the same teaching practices learned more in less time than students in an active-learning class, and reported more engagement.
- [How to teach yourself hard things](https://jvns.ca/blog/2018/09/01/learning-skills-you-can-practice/) — Julia Evans breaks self-teaching into skills you can practise: pinning down exactly what you don't understand, trusting what you do know, turning gaps into specific questions and finding good sources.
- [What is Science?](https://feynman.com/science/what-is-science/) — Richard Feynman's 1966 talk to science teachers on the difference between knowing the name of something and understanding it, used in the issue to back the habit of explaining an idea without its jargon.
- [In Search of an Understandable Consensus Algorithm (Raft paper)](https://raft.github.io/raft.pdf) — The paper that introduced Raft, a consensus algorithm for replicated logs designed to be easier to understand than Paxos, with a strong leader, randomised election timers and joint consensus for membership changes. The interviewee suggests reading it before turning to AI.
- [Jane Street's Socratic tutor skill](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) — An agent skill that turns an assistant into a tutor that asks one question at a time, tracks progress on a 0 to 5 skill map, checks strictly before moving up a level and ends with a mixed assessment.
- [Teaching computer programming with PRIMM: a sociocultural perspective](https://www.tandfonline.com/doi/full/10.1080/08993408.2019.1608781) — A study of the Predict, Run, Investigate, Modify, Make method across 13 schools and 493 students aged 11 to 14, which found better programming results than a control group. It supports the issue's advice to predict before you run code.
- [Transfer of test-enhanced learning: Meta-analytic review and synthesis](https://pubmed.ncbi.nlm.nih.gov/29733621/) — A 2018 meta-analysis of 122 experiments showing that practice testing (retrieval practice) improves learning that transfers to new questions, especially application and inference, though the effect depends on how similar the test and final questions are.

## Packages and tools

- [socratic-tutor (Jane Street agent_skills)](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md) — Agent skill that makes a coding assistant teach by questioning and track your level on a skill map. · area: ai-llm

## Worth learning next
- Retrieval practice and the testing effect for technical learning
- Building a small replicated KV store or WAL and breaking it on purpose
- The Raft paper

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/five-principles-to-tell-if-ai-taught
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a266cd72d6417f5)
