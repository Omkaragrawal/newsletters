---
title: "How CI/CD Works - A Deep Dive"
source: "System Design One"
date: 2026-08-28
topic: devops-observability
tags: [ci-cd, continuous-delivery, deployment-strategies, github-actions, gitops]
link: "https://newsletter.systemdesign.one/p/how-does-a-ci-cd-pipeline-work"
gmail_thread: "1a048d17bc42108a"
---

## Summary

Part 4 of System Design One's DevOps series, by guest author Ayaan (a CKA), explains what a CI/CD pipeline does between a git push and production. The free part separates Continuous Integration, Continuous Delivery and Continuous Deployment, then walks the five pipeline stages (source, build, test, release, deploy) and the runners that execute jobs. The paid remainder (Pipeline as Code, secrets and supply-chain controls, approval gates, post-deploy health signals and SLOs, and why mature pipelines lead to GitOps) is for subscribers only.

## Key takeaways

- Build once, deploy everywhere: the build produces one immutable, versioned artifact (image, JAR, binary) that is promoted unchanged through every environment; rebuilding for staging or production introduces drift between what was tested and what ships.
- Never deploy `latest` in production pipelines: it is a mutable pointer, so pin to a version tag or a content digest.
- Continuous Delivery keeps every change releasable with a human deciding when to ship; Continuous Deployment removes that approval and needs comprehensive tests, fast rollback and quick regression monitoring. Most organisations sit between the two.
- Keep core-suite feedback under about 10 minutes, or developers stop trusting the pipeline; parallel jobs and test sharding split the suite across runners.
- Speed up builds with dependency caching and Docker layer caching, ordering the Dockerfile from least to most frequently changed.
- Branch strategy shapes pipeline behaviour: trunk-based development surfaces problems fastest but needs strong tests and feature flags; feature branches are safer but delay integration; GitFlow adds structure and slows the path to production.
- Slow or overloaded runners are a common cause of slow pipelines; self-hosted runners give hardware and network control at the cost of owning maintenance and scaling.

## Links

The issue's only links are a sponsor webinar and the guest author's social profiles, which are left out. The rest of the article is behind the paywall.

## Packages and tools

- [GitHub Actions](https://github.com/features/actions) — CI/CD platform with platform-managed and self-hosted runners. · area: devops-infra
- [GitLab CI/CD](https://docs.gitlab.com/ee/ci/) — GitLab's pipeline system and runners. · area: devops-infra
- [Jenkins](https://www.jenkins.io/) — Self-hosted automation server whose agents run pipeline jobs. · area: devops-infra
- [Docker Hub](https://hub.docker.com/) — Container image registry. · area: devops-infra
- [Amazon ECR](https://aws.amazon.com/ecr/) — AWS container registry for versioned images. · area: devops-infra
- [Google Artifact Registry](https://cloud.google.com/artifact-registry) — GCP registry for containers and packages. · area: devops-infra
- [JFrog Artifactory](https://jfrog.com/artifactory/) — Universal artifact repository. · area: devops-infra

## Worth learning next

- A GitHub Actions pipeline for a Node.js service that builds one Docker image, tags it with the commit SHA, pushes to ECR and deploys that same digest to staging and production.
- GitOps with Argo CD or Flux on Kubernetes, the next step the article points to for detecting drift after deployment.
- Deployment strategies (blue-green, canary) and automated rollback on error-rate or latency signals.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-does-a-ci-cd-pipeline-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a048d17bc42108a)
