---
title: "Day 81: A Recommendation System for Troubleshooting"
source: "System Design Course"
date: 2026-10-20
topic: system-design
tags: [recommendation-systems, incident-response, circuit-breaker, graceful-degradation, search]
link: "https://sdcourse.substack.com/p/day-81-a-recommendation-system-for"
gmail_thread: "1a1589ba15a37d2b"
---

## Summary

Day 81 of the hands-on Java system design course builds a service that suggests fixes for new production incidents based on similar past ones. It has an ingestion service that turns each resolved incident into a 12-dimensional feature vector stored with its fix, a recommendation engine that ranks past incidents by cosine similarity, Bayesian confidence and recency, a feedback loop that adjusts confidence when engineers accept or reject a suggestion, and an API gateway with a circuit breaker. The free part explains two key design choices: content-based over collaborative filtering, and hand-engineered features over learned embeddings. The implementation itself is for paid subscribers.

## Key takeaways

- Most incidents (a cited 60 to 80 percent) repeat earlier ones; the hard part is finding the old fix, so treat this as a retrieval problem, not an ML showcase.
- Collaborative filtering needs dense interaction data, but most incidents get zero or one feedback event; content-based filtering works from a single labelled example and gives useful results on day one.
- Twelve hand-picked features (severity, hashed error-signature buckets, service identity, five snapshot metrics, cyclical time-of-day features) are easy to explain during a retro, unlike a 768-dimension embedding.
- Move to embeddings only when precision-at-5 on feedback data plateaus.
- Engineer accept/reject feedback updates a confidence score, so poor suggestions fade over time.
- The recommendation panel sits behind a circuit breaker so it returns empty instead of hanging the incident view.

## Links

- [Day 81: A Recommendation System for Troubleshooting](https://sdcourse.substack.com/p/day-81-a-recommendation-system-for) — The lesson itself; the free part frames incident recommendations as a retrieval problem and defends content-based filtering and 12 hand-built features over collaborative filtering and embeddings, then stops at a paywall before the implementation.

## Packages and tools

- [BERT](https://github.com/google-research/bert) — Named as the 768-dimension embedding model the lesson avoids because its similarity scores are hard to explain in an incident review. · area: ai-llm
- [Jira](https://www.atlassian.com/software/jira) — Mentioned as one of the places where past incident fixes get buried and lost. · area: utilities

## Worth learning next

- Cosine-similarity search with pgvector, and when to move to approximate nearest neighbour indexes
- Circuit breakers and fallbacks for non-critical UI dependencies in a Node.js gateway

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-81-a-recommendation-system-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1589ba15a37d2b)
