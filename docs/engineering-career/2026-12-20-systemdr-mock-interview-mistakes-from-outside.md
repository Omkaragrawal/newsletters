---
title: "Mock Interview Mistakes: What I See from the Outside"
source: "systemdr"
date: 2026-12-20
topic: engineering-career
tags: [system-design-interview, interview-prep, interviews, communication]
link: "https://systemdr.systemdrd.com/p/mock-interview-mistakes-what-i-see"
gmail_thread: "1a29180c6f848cd7"
---

## Summary

An observer of many mock system design interviews lists five habits that feel fine to the candidate but read badly to the interviewer: narrating without committing, answering a different question than the one asked, treating follow-ups as corrections, going silent after finishing early, and closing with a hedge. Each comes with a concrete fix. The post ends with a pitch for a paid cohort, which is not covered here.

## Key takeaways

- Commit to a decision every 3 to 4 minutes ("I'm leaning toward X because of Z"); listing options and saying "it depends" reads as not having decided, even if you revisit the choice later.
- Before answering a probe, restate it in your head for about 5 seconds. "What happens when the cache node fails?" is about the user impact, the data on that node and the recovery path, not how consistent hashing balances load in normal operation.
- Treat "what if traffic were 10x?" as an extension, not a correction: name the first component that breaks, why, and the fix, and say the rest scales, instead of rebuilding the whole design.
- If you finish early, spend the spare minutes naming the two or three parts you are least sure of (for example last-writer-wins for offline sync) and working through their edge cases; self-critique is evidence of seniority.
- Don't end with "this is just one way to do it". A design needs to be defensible, not perfect; close on the part you are most confident about.

## Links

- [Mock Interview Mistakes: What I See from the Outside](https://systemdr.systemdrd.com/p/mock-interview-mistakes-what-i-see) — The post itself; it has no outbound content links apart from a paid drill-card product, which is left out.

## Worth learning next

- Practise "failure probe" answers for your own past systems (a webhook pipeline, a queue consumer): what fails, what data is lost, how it recovers.
- Capacity estimation drills so a 10x follow-up has a ready "first bottleneck" answer.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/mock-interview-mistakes-what-i-see
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29180c6f848cd7)
