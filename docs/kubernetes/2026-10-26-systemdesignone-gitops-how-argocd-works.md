---
title: "GitOps Deep Dive: How ArgoCD Works"
source: "System Design One"
date: 2026-10-26
topic: kubernetes
tags: [kubernetes, ci-cd, reconciliation, secrets-management, least-privilege, deployments]
link: "https://newsletter.systemdesign.one/p/how-argocd-works-gitops-kubernetes"
gmail_thread: "1a178415bd914ec7"
---

## Summary

A guest post (part 5 of a DevOps series) on GitOps and ArgoCD. A push-based CI/CD pipeline deploys and then has no idea what happens in the cluster, so manual kubectl edits and hotfixes slowly drift production away from Git. GitOps makes Git the single source of truth: CI builds and publishes an image and then commits the new image tag, and an agent inside the cluster pulls and reconciles. The post covers the four OpenGitOps principles, the security difference between push and pull, and ArgoCD's five core components. The email is a teaser and stops before the reconciliation loop, sync policies, ApplicationSets and production concerns.

## Key takeaways

- The four OpenGitOps principles: declarative desired state, versioned and immutable (every change is a Git commit, rollback is a revert), pulled automatically by an in-cluster agent, and continuously reconciled.
- Drift happens through manual edits, autoscalers or partial updates; the sync policy decides whether ArgoCD only reports drift or corrects it automatically (self-heal).
- Push model: cluster credentials live in CI, next to every third-party action and dependency, so a compromised pipeline is effectively a compromised cluster, often with cluster-admin rights.
- Pull model: ArgoCD runs inside the cluster with scoped RBAC and credentials never leave it; a compromised CI can only change Git, which is reviewable and auditable before it reaches production.
- API Server: gRPC and REST entry point for the UI, CLI and integrations, and handles authentication and authorization.
- Repo Server: clones repos and renders plain YAML, Helm, Kustomize or Jsonnet, isolated from the controller because rendering is CPU-heavy and can fail.
- Application Controller (a StatefulSet) diffs desired against live state each cycle; Redis is only a cache in front of the Kubernetes API, so losing it hurts performance, not correctness; the Notifications Controller sends OutOfSync, sync failure and health alerts to Slack, PagerDuty or webhooks.

## Links

- [GitOps Deep Dive: How ArgoCD Works](https://newsletter.systemdesign.one/p/how-argocd-works-gitops-kubernetes) — The article itself, whose free teaser has no outbound references: it explains configuration drift, the four OpenGitOps principles, push versus pull credentials, and ArgoCD's five core components. Its other links are the guest author's social profiles and a sponsor, and the reconciliation, ApplicationSets and production sections are paywalled.

## Packages and tools

- [Argo CD](https://github.com/argoproj/argo-cd) — Declarative GitOps continuous delivery controller for Kubernetes that pulls desired state from Git and reconciles the cluster; ships a web UI and the `argocd` CLI. · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Container orchestrator whose declarative resources make GitOps possible; manual `kubectl` edits are the main source of drift. · area: devops-infra
- [Helm](https://helm.sh/) — Kubernetes package manager; Helm charts are one of the formats the Repo Server renders. · area: devops-infra
- [Kustomize](https://kustomize.io/) — Template-free overlay tool for Kubernetes YAML, also rendered by the Repo Server. · area: devops-infra
- [Jsonnet](https://jsonnet.org/) — Data templating language supported as a manifest source in ArgoCD. · area: devops-infra
- [Redis](https://redis.io/) — In-memory store used by ArgoCD only as a cache in front of the Kubernetes API. · area: databases-orms
- [PagerDuty](https://www.pagerduty.com/) — Incident alerting service, one of the destinations for the Notifications Controller. · area: observability

## Worth learning next

- Install ArgoCD on a local kind or minikube cluster and deploy a Node.js service from a Git repo with automated sync and self-heal.
- Helm vs Kustomize for managing per-environment config.
- Secrets in GitOps (Sealed Secrets or External Secrets Operator with AWS Secrets Manager).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-argocd-works-gitops-kubernetes
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a178415bd914ec7)
