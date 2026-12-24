---
title: "Kubernetes - A Deep Dive"
source: "System Design One"
date: 2026-07-13
topic: kubernetes
tags: [kubernetes, control-plane, etcd, reconciliation, scheduling]
link: "https://newsletter.systemdesign.one/p/kubernetes-architecture"
gmail_thread: "19f5b31260e410d8"
---

## Summary

Part 3 of the DevOps Mastermind series, written by guest author Ayaan, a Certified Kubernetes Administrator. It starts with why Kubernetes exists (Google's Borg, then microservices across many servers), then explains the desired-state versus actual-state model and the reconciliation loop, and walks through the five control-plane components: kube-apiserver, etcd, kube-scheduler, kube-controller-manager and cloud-controller-manager. The email is a teaser for paid members and stops before the worker-node components (kubelet, kube-proxy, container runtime), the kubectl-apply-to-running-pod walkthrough, the core objects and the "when not to use Kubernetes" section.

## Key takeaways

- Everything is reconciliation: you declare a desired state (for example 3 replicas), controllers keep comparing it with the actual state through the API server, and they act on any gap, which is what gives self-healing, rolling updates and scaling.
- The kube-apiserver is the only hub: components never talk to each other directly, every request is authenticated and authorised there, and it is the only component that reads and writes etcd.
- etcd holds the whole cluster state and is the source of truth; lose it without a backup and the cluster no longer knows what should run, so regular etcd backups are a production must.
- The scheduler only picks a node: it filters out nodes that lack CPU, memory or GPU or are under maintenance, scores the rest, writes the assignment through the API server, and the kubelet on that node then starts the containers.
- kube-controller-manager bundles many control loops (node, replication, deployment, endpoint, namespace, service account, job); the cloud-controller-manager keeps provider logic (load balancers, volumes, VMs) out of core Kubernetes so the same cluster code runs on AWS, GCP, Azure or on-prem.

## Links

- The guest author's profiles and the earlier parts of the DevOps Mastermind series are only linked through tracking redirects in the email. (not read: failed)

## Packages and tools

- [Kubernetes](https://github.com/kubernetes/kubernetes) — Container orchestrator; this issue covers its control plane. · area: devops-infra
- [etcd](https://github.com/etcd-io/etcd) — Distributed key-value store that holds all Kubernetes cluster state. · area: databases-orms
- [kubectl](https://kubernetes.io/docs/reference/kubectl/) — Kubernetes CLI that sends requests to the API server over HTTPS. · area: cli-terminal

## Worth learning next

- Write a tiny controller (for example with client-go or the Node.js Kubernetes client) to see the watch-and-reconcile loop in practice.
- etcd backup and restore with `etcdctl snapshot save` and what managed services like EKS do for you.
- Scheduler tuning: requests and limits, node affinity, taints and tolerations for a Node.js service fleet.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/kubernetes-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f5b31260e410d8)
