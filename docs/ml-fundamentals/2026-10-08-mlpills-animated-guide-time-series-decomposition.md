---
title: "An Animated Guide to Time Series Decomposition"
source: "Machine Learning Pills"
date: 2026-10-08
topic: ml-fundamentals
tags: [time-series, seasonality, anomaly-detection, statistics]
link: "https://mlpills.substack.com/p/an-animated-guide-to-time-series-44b"
gmail_thread: "1a11afd424316ecf"
---

## Summary

The email introduces an animated video that decomposes a sales time series into trend, seasonality and remainder to answer whether a 20% jump is real growth or just December. It lists the steps of classical decomposition, additive vs multiplicative models, using the remainder for anomaly spotting, why STL is often better, and Python with statsmodels.

## Key takeaways

- A series splits into trend, seasonality and remainder; additive models add them, multiplicative models multiply them, and taking a log turns multiplicative into additive.
- Classical decomposition: a 12-month centred moving average for trend, monthly averages for the seasonal part, and subtraction for the remainder.
- The remainder should look like noise; spikes in it point to anomalies.
- Classical decomposition has limits (edges, fixed seasonality), so STL is often the better choice.
- In the example, raw sales rose 20% but the seasonally adjusted series moved only 0.2%.

## Links

- [An Animated Guide to Time Series Decomposition](https://mlpills.substack.com/p/an-animated-guide-to-time-series-44b) — The post with the video; it also links the previous video in the time series series (redirect only).

## Packages and tools

- [statsmodels](https://www.statsmodels.org/) — Python library whose `STL` and `seasonal_decompose` are used in the code part. · area: utilities

## Worth learning next

- Seasonality-aware alerting thresholds for business and traffic metrics (avoiding Monday-morning or month-end false alarms).
- STL decomposition on request-rate data for capacity planning.

## Source

- Issue on the web: https://mlpills.substack.com/p/an-animated-guide-to-time-series-44b
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11afd424316ecf)
