---
title: "If I had 12 weeks before interviews, I'd learn in this order"
source: "The Coding Gopher"
date: 2026-12-28
topic: engineering-career
tags: [interview-prep, system-design-interview, learning, career-growth]
link: "https://thecodinggopher.substack.com/p/your-12-week-plan-to-get-interview"
gmail_thread: "1a2bd9e67663cbf3"
---

## Summary

A free 12-week interview plan at about six hours a week, where every week has something to read, something to do and a pass/fail test that decides whether you move on. Weeks 1 to 3 cover the building blocks (scoping and estimates, storage and indexes, replication and failure), weeks 4 and 5 four timed full designs, weeks 6 to 9 eight LeetCode problems a week grouped by pattern, weeks 10 and 11 RAG and agent design, and week 12 three mock rounds plus four prepared work stories. It leans on retrieval practice (recall with the page closed) and spaced review, with a four-week compressed version.

## Key takeaways

- Study with the page closed: in the cited retrieval-practice experiments, students who wrote down what they remembered did about 50% better a week later than those who drew concept maps with the text open; the spot where you get stuck is what to reread.
- Gate each week on a test you can fail ("design Instagram's estimates on paper in five minutes", "answer: the payment call timed out, did the customer pay?") instead of finishing a syllabus and hoping.
- In a design round, add a component only after you've found the pain with numbers (for example 1,200 reads a second on one database), not because designs usually have caches.
- Do each coding problem twice, the second time from an empty file two days later, and name the pattern out loud before typing; 32 problems done twice beats a long list done once.
- For AI design questions, be able to say which half failed when an answer is wrong (search or model), and why 11 of 20 vs 14 of 20 on an agent eval proves little while 11 vs 18 is worth believing.
- Space reviews further apart the further away the test is (a day or two for a test in a week, weeks for a test in a year); a simple topic / learned / again-on / stuck-at table is enough tracking.

## Links

### Weeks 1 to 3: building blocks

- How to approach any system design question — Guide to shrinking a vague prompt with questions before designing. (not read: from issue text; redirect-only link)
- Back-of-the-envelope estimates — How to put rough numbers on traffic and storage, as in 10 million users x 20 photo views a day = about 2,300 views a second. (not read: from issue text; redirect-only link)
- Load balancing — Explainer on spreading traffic across servers. (not read: from issue text; redirect-only link)
- Database indexing — How an index finds one row and what it costs on every write. (not read: from issue text; redirect-only link)
- SQL or NoSQL — When to choose each kind of store. (not read: from issue text; redirect-only link)
- Caching strategies — Common cache patterns and their trade-offs. (not read: from issue text; redirect-only link)
- Replication — Copying data across nodes and what happens when one stops answering. (not read: from issue text; redirect-only link)
- Sharding — Splitting data across machines. (not read: from issue text; redirect-only link)
- Queues and streams — Asynchronous messaging basics for designs. (not read: from issue text; redirect-only link)
- Idempotency and retries — Making retries safe, the core of the timed-out payment question. (not read: from issue text; redirect-only link)
- The CAP theorem — Optional reading on consistency versus availability under partition. (not read: from issue text; redirect-only link)

### Weeks 4 and 5: full designs

- Design a URL shortener — Worked design to read only after a 45-minute attempt of your own. (not read: from issue text; redirect-only link)
- Design a rate limiter — The second small design to try on a timer. (not read: from issue text; redirect-only link)
- Design a chat app — A larger design to practise out loud with interruptions. (not read: from issue text; redirect-only link)
- Design a notification system — Another out-loud practice design. (not read: from issue text; redirect-only link)
- The ten most common system design questions — A list of further practice prompts. (not read: from issue text; redirect-only link)

### Weeks 10 and 11: AI systems

- Dice report on AI skills in tech job postings — Source for the claim that about half of US tech postings in September 2025 asked for AI skills. (not read: from issue text; redirect-only link)
- How LLM inference works — What goes into and comes out of a model at serving time. (not read: from issue text; redirect-only link)
- RAG or fine-tuning — When to retrieve and when to train. (not read: from issue text; redirect-only link)
- How vector search works — The retrieval half of a RAG design. (not read: from issue text; redirect-only link)
- How AI agents work — A model in a loop with tools. (not read: from issue text; redirect-only link)
- What a harness is — The prompts, tools and checks around an agent. (not read: from issue text; redirect-only link)
- AI terms people will use — A glossary for AI design rounds. (not read: from issue text; redirect-only link)

### Sources

- Karpicke and Blunt, "Retrieval practice produces more learning than elaborative studying with concept mapping", Science, 2011 — The retrieval-practice experiments with about 200 students; numbers via a Purdue University summary. (not read: from issue text; redirect-only link)
- Cepeda et al., "Spacing effects in learning", Psychological Science, 2008 — Study of over 1,350 people on the best gap before reviewing, which grows with the time until the test. (not read: from issue text; redirect-only link)
- interviewing.io, "How do I know if I am ready to interview at FAANG?" — Survey where the predicted chance of passing a Google phone screen rose from 69% after two mock interviews to 76% after three, among its own users. (not read: from issue text; redirect-only link)
- Tech Interview Handbook, coding interview study plan — The 12-week coding-only frame at about 11 hours a week that this plan adapts. (not read: from issue text; redirect-only link)

## Packages and tools

- [LeetCode](https://leetcode.com/) — Source of the 32 free practice problems, eight a week by pattern (windows and maps, binary search and heaps, trees and graphs, backtracking and DP). · area: utilities
- [SQLite](https://www.sqlite.org/) — Used in the week-2 Python exercise: a million-row table where one lookup drops from 54 ms (SCAN) to 0.1 ms (SEARCH USING INDEX) after adding an index. · area: databases-orms

## Worth learning next

- Rerun the week-2 index experiment in Postgres from Node.js and read the `EXPLAIN ANALYZE` output before and after.
- Practise the "payment call timed out" answer: idempotency keys, retries and reconciliation, which map directly to webhook and payment-gateway work.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/your-12-week-plan-to-get-interview
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2bd9e67663cbf3)
