---
title: "#15: \"just upload it to ChatGPT?\""
source: "Handpicked Berlin (Careers)"
date: 2026-06-18
topic: engineering-career
tags: [berlin, labor-market, ai-slop, supply-chain-security, interviews]
link: "https://careers.handpickedberlin.com/p/15-just-upload-it-to-chatgpt"
gmail_thread: "19ed91bc8b6f8d3a"
---

## Summary

Issue 15 of Handpicked Careers, a Berlin newsletter for tech and startup workers. The pinned piece is a translator's account of being told to "just upload it to ChatGPT", which the editor ties to a broader point: AI output impresses most the people who know least about the subject, and AI-made drafts handed to freelancers are often harder to edit than starting fresh. The issue lists nine German funding rounds, and its "career compass" covers hiring signals, Germany missing the EU pay transparency deadline, a LinkedIn interview scam that plants a backdoor through `npm install`, and Reddit threads on Revolut's hiring process, the best EU cities to start a career, and researching your interviewers. Job listings, events, partner ads and the guest's coffee-talk picks are left out.

## Key takeaways

- Fake recruiters now send "take a look at this repo" tasks whose `prepare` script runs a remote payload on `npm install`; never install dependencies of an unvetted repo outside a sandbox.
- The less you know about a topic, the more impressive AI output looks; experts spot its errors, and AI-generated drafts are often slower to fix than writing from scratch.
- Germany missed the deadline to transpose the EU Pay Transparency Directive; the editor expects at most a fine.
- Funding in Germany this week was dominated by AI: NEURA Robotics raised $1.4B (Series C) for humanoid robots, alongside seed rounds for AI audit quality (Cortea, €12M), SAP migration automation, B2B payment agents and agentic commerce.
- Hiring signals: Bending Spoons (owner of Komoot, Eventbrite, WeTransfer) filed for a multi-billion-euro IPO; Siemens Energy expects growth from AI data-centre gas turbines; Rheinmetall and Hensoldt plan thousands of hires as defence job postings rose 65% since 2021.
- Reading up on your interviewers' LinkedIn profiles before an interview is recommended as a practical edge.

## Links

- [Don't you just upload it to ChatGPT?](https://correresmidestino.com/dont-you-just-upload-it-to-chatgpt/) — A freelance translator recounts an HR worker suggesting she hand her deadlines to ChatGPT, and argues that translation needs human judgement, localisation and creativity, AI needs constant oversight, and skilled work shouldn't be paid less because AI exists.
- [Germany faces EU penalty over gender pay gap directive (DW)](https://www.dw.com/en/germany-faces-eu-penalty-over-gender-pay-gap-directive/a-77527802) — Deutsche Welle on Germany missing the deadline to implement the EU Pay Transparency Directive and the penalty it could face. (not read: failed)
- [The LinkedIn backdoor](https://roman.pt/posts/linkedin-backdoor/) — A fake recruiter asked the author to look at a repo's "deprecated Node modules"; a test file fetched and ran remote code, triggered by a `prepare` script on `npm install`. Advice: distrust unsolicited repo reviews, don't install unvetted code, inspect it read-only or in a sandbox.
- [Revolut's Data Analytics Engineer hiring process (Reddit)](https://www.reddit.com/r/cscareerquestionsEU/comments/1tywmda/revoluts_data_analytics_engineer/) — A candidate's write-up of Revolut's interview stages for a data analytics engineer role. (not read: failed)
- [Best city to start a career (Reddit)](https://www.reddit.com/r/cscareerquestionsEU/comments/1u2tv60/best_city_to_start_career/) — Discussion of which European cities are best for an early tech career; the editor argues for Berlin (English-friendly, many openings, cheaper than London). (not read: failed)
- [Researching your interviewers' LinkedIn profiles (Reddit)](https://www.reddit.com/r/jobsearchhacks/comments/1s817nc/i_stalked_the_linkedin_profiles_of_my/) — A job seeker reports that studying interviewers' backgrounds beforehand helped in interviews. (not read: failed)

## Packages and tools

- [npm](https://www.npmjs.com) — Its `prepare` lifecycle script runs automatically on `npm install`, which the LinkedIn backdoor abused to execute a payload. · area: security

## Worth learning next

- npm lifecycle scripts and supply-chain defences (`--ignore-scripts`, sandboxed installs, reviewing `package.json` before install).
- Salary transparency rules in the EU and how they change negotiation.

## Source

- Issue on the web: https://careers.handpickedberlin.com/p/15-just-upload-it-to-chatgpt
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ed91bc8b6f8d3a)
