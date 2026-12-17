---
title: "The Statistics Roadmap for Data Analysts and AI Engineers"
source: "AI Engineering Insider"
date: 2026-12-09
topic: ml-fundamentals
tags: [statistics, ab-testing, evals, interview-prep, calibration]
link: "https://aiengineeringinsider.substack.com/p/the-statistics-roadmap-for-data-analysts"
gmail_thread: "1a25bfbfefe35e1c"
---

## Summary

The roadmap from the authors' statistics book for data and AI engineers, in five stages: describing data and uncertainty, inference, statistics inside ML, advanced topics (Bayesian methods, resampling, calibration, A/B testing, causal inference, drift, LLM evaluation) and interview prep. It lists interview questions candidates reported from big tech and 100 drill questions by chapter, many framed around latency, evals and LLM systems. The code is in a free public repository.

## Key takeaways

- Percentiles cannot be averaged across servers: merge the raw data or histograms, and put a confidence interval on p99 with a bootstrap; report p50 and p99, not just the mean.
- Base rates dominate: a toxicity classifier with 99% recall and 1% false positives on 0.2%-prevalence traffic flags mostly non-toxic messages, so a "95% accurate" detector can be wrong most of the time it fires.
- Reliability compounds: an 8-step agent workflow at 97% per step succeeds end to end only about 78% of the time.
- Zero failures on a 40-item safety eval does not mean a 0% failure rate; use a Wilson interval, size eval sets for the difference you need to detect, and treat a 1.5-point benchmark lead on 1,000 items with suspicion.
- A/B hygiene: check sample ratio mismatch (50.8% versus a planned 50% can matter), correct for multiple metrics, avoid peeking, and use CUPED to cut variance.
- Poisson is a poor model for output token counts and latency is usually log-normal; skewed latency calls for non-parametric or bootstrap tests rather than a plain t-test.
- Evaluate LLM judges before trusting them, prefer Bradley-Terry over Elo for leaderboards, and use the unbiased pass@k estimator.

## Links

- [statistics-for-ai-engineer](https://github.com/aiengineeringinsider/statistics-for-ai-engineer) — Free code repository for the book's chapters and drills. (not read: from issue text)
- [IGotAnOffer: Meta data science interview](https://igotanoffer.com/blogs/tech/facebook-data-science-interview) — Compilation of reported Meta data-science questions (experiment design, metric drops, cannibalisation). (not read: from issue text)
- [Interview Query: statistics and A/B testing questions](https://www.interviewquery.com/p/statistics-ab-testing-interview-questions) — Common A/B and probability questions (p = 0.04 validity, test duration, network effects, novelty effects). (not read: from issue text)
- [DataLemur: statistics interview questions](https://datalemur.com/blog/statistics-interview-questions-data-science) — Further common statistics questions for data roles. (not read: from issue text)

### Reported interview questions (Glassdoor reviews)

- [Uber: explain a p-value; dice expected value](https://www.glassdoor.com.au/Interview/Uber-Interview-E575263-RVW46704504.htm) — (not read: from issue text)
- [Pinterest: explain a p-value](https://www.glassdoor.com.au/Interview/Pinterest-Interview-E503467-RVW45737924.htm) — (not read: from issue text)
- [Amazon: explain a p-value](https://www.glassdoor.co.in/Interview/Amazon-Interview-E6036-RVW87535065.htm) — (not read: from issue text)
- [Meta: variance of the binomial](https://www.glassdoor.com.au/Interview/Meta-Interview-E40772-RVW25165125.htm) — (not read: from issue text)
- [Amazon: what is variance](https://static.glassdoor.com.mx/Interview/Amazon-Interview-E6036-RVW74844954.htm) — (not read: from issue text)
- [Amazon: compute a median in Python](https://www.glassdoor.com.au/Interview/Amazon-Interview-E6036-RVW75830381.htm) — (not read: from issue text)
- [Amazon: mean $50k, median $100k](https://www.glassdoor.ca/Interview/Amazon-Interview-E6036-RVW69601447.htm) — (not read: from issue text)
- [Amazon: 1,000 people, none with the disease](https://www.glassdoor.com/Interview/Amazon-Interview-E6036-RVW5833904.htm) — (not read: from issue text)
- [Amazon: linear regression assumptions, Pearson vs Spearman](https://www.glassdoor.co.uk/Interview/Amazon-Interview-E6036-RVW103632729.htm) — (not read: from issue text)
- [Amazon: bias in a regression](https://www.glassdoor.ca/Interview/Amazon-Interview-E6036-RVW67968358.htm) — (not read: from issue text)
- [Amazon: regression toward the mean](https://www.glassdoor.co.in/Interview/Amazon-Interview-E6036-RVW31313098.htm) — (not read: from issue text)
- [Google: probability of 1000 from a standard normal](https://static.glassdoor.it/Interview/Google-Interview-E9079-RVW61411541.htm) — (not read: from issue text)
- [Google: sampling from a uniform generator](https://www.glassdoor.co.in/Interview/Google-Interview-E9079-RVW34004414.htm) — (not read: from issue text)
- [Google: when a Gaussian mixture model applies](https://www.glassdoor.co.in/Interview/Google-Interview-E9079-RVW52733999.htm) — (not read: from issue text)
- [Google: is a 5% click lift good](https://www.glassdoor.co.in/Interview/Google-Interview-E9079-RVW24750868.htm) — (not read: from issue text)
- [Google: distribution of simulated p-values](https://static.glassdoor.com.br/Interview/Google-Interview-E9079-RVW52022831.htm) — (not read: from issue text)
- [ML engineer interviews: bias-variance and cross-validation](https://clear.glassdoor.nl/Interview/machine-learning-engineer-interview-questions-SRCH_KO0,25_IP818.htm) — (not read: from issue text)

## Worth learning next

- Latency statistics for backend SLOs: histogram-based percentiles (HDR histograms, Prometheus histograms) instead of averaged p99s.
- Sizing and comparing LLM eval sets (paired tests, Wilson intervals) for changes to prompts or models.

## Source

- Issue on the web: https://aiengineeringinsider.substack.com/p/the-statistics-roadmap-for-data-analysts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a25bfbfefe35e1c)
