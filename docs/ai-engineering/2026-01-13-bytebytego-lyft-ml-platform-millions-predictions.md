---
title: "How Lyft Built an ML Platform That Serves Millions of Predictions Per Second"
source: "ByteByteGo"
date: 2026-01-13
topic: ai-engineering
tags: [ml-platform, model-serving, microservices, platform-engineering, case-study]
link: "https://blog.bytebytego.com/p/how-lyft-built-an-ml-platform-that"
gmail_thread: "19bb835d5aff7cf9"
---

## Summary

A walkthrough of LyftLearn Serving, Lyft's platform for real-time model inference behind pricing, driver incentives, fraud detection and ETAs. Lyft split the problem into a data plane (runtime load, latency, memory) and a control plane (deploys, versioning, experiments, compatibility), replaced a shared monolithic serving system with one generated microservice per team, and added a config generator, model self-tests and layered docs. More than 40 teams now serve hundreds of millions of predictions a day on it.

## Key takeaways

- Instead of one shared serving service, the platform generates an independent repo and microservice per team (Flask on Gunicorn behind Envoy, on Kubernetes), so each team owns its deploys, library versions and on-call, and one team's break can't take down another's models.
- A Yeoman-based generator asks a few questions and produces a deployable repo with Kubernetes, Terraform and Envoy config, example load/predict code, test templates and CI/CD; this self-service onboarding is what let the platform scale to 40+ teams.
- Teams only write two functions, `load` (deserialise the model) and `predict` (preprocess and call it); the platform library handles model versions, shadowing new models beside production, schema checks, metrics, logs and analytics around them.
- Model self-tests store sample inputs and expected outputs with the model binary and run them on every model load and in CI, catching breakage from library or image upgrades before deploy.
- Lessons: define what "model" means in every conversation (code, weights, file, binary, in-memory object), expect models to serve forever so backward compatibility matters, invest in docs (Diátaxis), align with power users, and prefer boring technology.

## Links

- [Powering millions of real-time decisions with LyftLearn Serving](https://eng.lyft.com/powering-millions-of-real-time-decisions-with-lyftlearn-serving-9bb1f73318dc) — Lyft's own write-up: data and control planes, team isolation through generated microservices, the config generator, model self-tests and documentation.
- [LyftLearn: ML model training infrastructure built on Kubernetes](https://eng.lyft.com/lyftlearn-ml-model-training-infrastructure-built-on-kubernetes-aef8218842bb) — The training side: fast iteration, no restrictions on ML libraries, API/CLI/GUI access layers, per-job cost visibility and Kubernetes-based architecture.
- [Scaling productivity on microservices at Lyft (part 1)](https://eng.lyft.com/scaling-productivity-on-microservices-at-lyft-part-1-a2f5d9a77813) — How splitting a PHP monolith into Python and Go services first sped teams up, then dev tooling (Devbox, then the shared remote Onebox) struggled with slow integration tests and unclear ownership.

## Packages and tools

- [Flask](https://flask.palletsprojects.com/) — Python web framework serving the inference HTTP endpoints. · area: web-frameworks
- [Gunicorn](https://gunicorn.org/) — Python WSGI server running the Flask worker processes. · area: web-frameworks
- [Envoy](https://www.envoyproxy.io/) — Proxy and service mesh in front of every serving instance. · area: http-networking
- [Yeoman](https://yeoman.io/) — Project scaffolding tool behind the per-team repo generator. · area: build-tooling
- [Kubernetes](https://kubernetes.io/) — Orchestrates the serving containers with dedicated CPU and memory. · area: devops-infra
- [Terraform](https://www.terraform.io/) — Infrastructure config generated for each serving service. · area: devops-infra
- [Diátaxis](https://diataxis.fr/) — Documentation framework (tutorials, how-tos, reference, explanation) used for the platform docs. · area: utilities

## Worth learning next

- Apply the "generate a repo per team" idea to internal Node.js service templates: one scaffolder that emits Dockerfile, Kubernetes manifests, CI and example handlers.
- Shadow traffic and self-tests for any model or rules engine you deploy, so a new version can be compared before it takes real traffic.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-lyft-built-an-ml-platform-that
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19bb835d5aff7cf9)
