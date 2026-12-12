---
title: "Issue #149 - Probability Distributions for Data Science"
source: "Machine Learning Pills"
date: 2026-11-25
topic: ml-fundamentals
tags: [statistics, probability, ab-testing, python]
link: "https://mlpills.substack.com/p/issue-149-probability-distributions"
gmail_thread: "1a213a2aa16ce6ae"
---

## Summary

A practical guide to choosing a probability distribution by starting from the quantity being modelled, using a conversion funnel and a support queue as running examples. Each distribution comes with a scipy snippet and a concrete probability question, such as how unusual 10 purchases out of 100 visitors is at a 5% baseline.

## Key takeaways

- Check the support first: counts are non-negative integers, durations are positive, rates live in [0, 1]. For discrete variables bar height is probability; for continuous ones probability is area under the density.
- Bernoulli models one yes/no outcome; binomial models successes over n independent trials (10+ purchases from 100 visitors at 5% has about 2.8% probability). Repeated visits by one user break independence and overstate precision in A/B tests.
- Poisson models counts in a window with mean equal to variance (4 tickets/hour gives 5.1% chance of 8 or more); if data is over-dispersed, split predictable periods or use a negative binomial.
- Exponential models the wait to the next event under a constant rate and is memoryless; the sum of k exponential waits is gamma-distributed (mean wait for the third ticket is 45 minutes at 15 minutes each).
- In scipy, `sf(k)` gives P(X > k), so use `sf(9)` for "10 or more".

## Links

- [Issue #149 - Probability Distributions for Data Science](https://mlpills.substack.com/p/issue-149-probability-distributions) — The article itself; it has no outbound references, and the free part covers Bernoulli, binomial, Poisson, exponential and gamma before cutting off at the normal and log-normal section.
- [Companion video](https://www.youtube.com/watch?v=L7mH1QHY7DE) — The video version of the issue, which the article embeds as a walkthrough of choosing and checking distributions. (not read: failed)

## Packages and tools

- [SciPy](https://scipy.org/) — Scientific Python library; the issue uses scipy.stats for bernoulli, binom, poisson, expon and gamma · area: utilities
- [NumPy](https://numpy.org/) — Array library used for the issue's simulated data · area: utilities
- [Matplotlib](https://matplotlib.org/) — Plotting library used for the issue's distribution charts · area: utilities

## Worth learning next

- Poisson arrivals and queueing basics for capacity planning of backend workers and support queues.
- Reading A/B test results on product features with proper independence assumptions.

## Source

- Issue on the web: https://mlpills.substack.com/p/issue-149-probability-distributions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a213a2aa16ce6ae)
