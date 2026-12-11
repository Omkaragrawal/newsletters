---
title: "GitOps Deep Dive: How ArgoCD Works"
source: "System Design One"
date: 2026-10-26
topic: kubernetes
tags: [kubernetes, ci-cd, reconciliation, secrets-management, least-privilege, deployments]
link: "https://newsletter.systemdesign.one/p/how-argocd-works-gitops-kubernetes"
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

## Worth learning next

- Install ArgoCD on a local kind or minikube cluster and deploy a Node.js service from a Git repo with automated sync and self-heal.
- Helm vs Kustomize for managing per-environment config.
- Secrets in GitOps (Sealed Secrets or External Secrets Operator with AWS Secrets Manager).
