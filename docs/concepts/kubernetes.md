---
title: "Kubernetes: concepts"
topic: kubernetes
updated: 2026-12-23
---

# Kubernetes

Coverage here is thin: only 5 notes sit in `kubernetes/` (a 40-concept primer, the control-plane walkthrough, GitOps with ArgoCD, multi-container pod patterns and probes). This page leans on 29 related notes from kafka-messaging, system-design, devops-observability, architecture, cloud-aws, security, ai-engineering and a few other folders that touch Kubernetes in passing. It covers the reconciliation model, how traffic finds pods, stateful workloads, pod patterns, rollouts, autoscaling and cost, and security. It is a map of what the archive says, not a full Kubernetes course.

## Key ideas

### The control plane is a reconciliation loop
- The path from manifest to running service: `kubectl apply` sends a Deployment to the API server, which validates it and stores desired state in etcd; the controller manager creates ReplicaSets and pods to match; the scheduler places pods by resources and constraints; the kubelet on each node starts them through the container runtime; a Service gives a stable endpoint and an Ingress or Gateway exposes it outside the cluster.
  Sources: [Kubernetes explained for busy engineers](../kubernetes/2026-11-14-bytebytego-kubernetes-explained-busy-engineers.md)
- What runs where: each node runs the kubelet, a container runtime (containerd; Kubernetes no longer runs Docker directly) and kube-proxy, and production clusters mix general, memory-optimised, GPU and spot node pools. The cluster is the unit of administration and a security boundary, so environments are usually separate clusters rather than namespaces in one.
  Sources: [Kubernetes in 90 minutes: 40 core concepts](../kubernetes/2026-09-24-designgurus-kubernetes-40-core-concepts.md)
- Everything is reconciliation: controllers keep comparing actual state to desired state and act on the difference. That is why you edit desired state (YAML in Git) rather than poke at running pods, and why operators (custom controllers plus CRDs) extend Kubernetes the same way.
  Sources: [Kubernetes explained for busy engineers](../kubernetes/2026-11-14-bytebytego-kubernetes-explained-busy-engineers.md), [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)
- etcd runs Raft: writes commit once a majority acknowledges, so 3 members tolerate 1 failure and 5 tolerate 2, and slow disks (fsync per write) are the most common etcd problem. Controller-manager leadership uses a lease (15 s lease, 10 s renew deadline, 2 s retry), so failover takes about one lease duration.
  Sources: [Five algorithms for the backend whiteboard](../system-design/2026-10-24-pragmaticengineers-five-algorithms-backend-whiteboard.md), [Raft step by step](../system-design/2026-11-19-thecodinggopher-raft-consensus-step-by-step.md), [Leader election, leases and fencing](../system-design/2026-11-20-thecodinggopher-leader-election-leases-fencing-tokens.md)

### How traffic finds pods
- A ClusterIP Service is server-side service discovery: callers hit one stable virtual IP and kube-proxy (or a mesh sidecar) forwards to a healthy pod. On Kubernetes or ECS, use the platform's discovery and only build client-side logic for routing it cannot do.
  Sources: [Service discovery: client vs server](../architecture/2026-11-06-thecodinggopher-service-discovery-client-vs-server.md), [Microservices: 8 patterns](../architecture/2026-11-12-designgurus-microservices-8-patterns.md)
- When a request must reach the one pod that owns a key (Kafka Streams interactive queries, sharded in-memory state), a load-balanced Service is wrong. Use a StatefulSet with a headless Service (`clusterIP: None`): each pod gets a stable DNS name tied to its ordinal, e.g. `<pod>.<service>.<namespace>.svc.cluster.local`, that CoreDNS resolves to its current IP.
  Sources: [Service discovery for Kafka Streams](../kafka-messaging/2026-10-22-handsonkafka-lesson-70-service-discovery.md)
- Pod IPs change on restart and are reused quickly, so a stale IP can reach a different pod that answers successfully. Advertise the DNS name (from `HOSTNAME` and the namespace via the downward API), and make sure clients do not cache DNS forever (the JVM default caches successful lookups indefinitely; set about 30 s). Kafka 4.4 clients now keep retrying bootstrap DNS during node churn.
  Sources: [Service discovery for Kafka Streams](../kafka-messaging/2026-10-22-handsonkafka-lesson-70-service-discovery.md), [Kafka 4.4 changes](../kafka-messaging/2026-10-30-handsonkafka-kafka-4-4-six-changes.md)
- Workload kinds come up in interviews: Deployments for stateless replicas, StatefulSets for stable identity and storage (the ordinal also works as a unique machine ID for Snowflake-style ID generators), DaemonSets for one pod per node (log shippers, node agents).
  Sources: [AI engineering interviews in Europe](../ai-engineering/2026-11-03-aiengineeringinsider-ai-engineering-interviews-europe.md), [Snowflake, UUIDv7, ULID](../databases/2026-11-13-thecodinggopher-snowflake-ids-uuidv7-ulids.md)

### Multi-container pod patterns
- Containers in one pod share lifecycle and network namespace and talk over localhost or a shared volume, which lets cross-cutting features be added without a library per language. Sidecar is the umbrella term: log shipping (Fluent Bit), git-sync, cert refresh, Vault Agent secret injection.
  Sources: [Sidecar vs ambassador vs adapter](../kubernetes/2026-12-02-thecodinggopher-sidecar-ambassador-adapter.md)
- The difference is the direction of data flow. An ambassador proxies outbound calls (the app talks to `localhost:6379` and the proxy handles discovery, retries, mTLS, pooling); it sits on the critical path, so its failure is an outage. An adapter normalises what others read from the app (Prometheus exporters); its failure only loses observability.
  Sources: [Sidecar vs ambassador vs adapter](../kubernetes/2026-12-02-thecodinggopher-sidecar-ambassador-adapter.md)
- Costs: resources per replica, an extra hop to debug, and start/stop ordering. Native sidecars (init containers with `restartPolicy: Always`, stable since 1.29) fix ordering; eBPF and ambient meshes (Cilium, Istio ambient) move some proxy work out of every pod. Vitess's VTTablet is a real-world sidecar beside each MySQL instance.
  Sources: [Sidecar vs ambassador vs adapter](../kubernetes/2026-12-02-thecodinggopher-sidecar-ambassador-adapter.md), [Slack scaled MySQL with Vitess](../databases/2026-11-06-betterengineers-slack-scaled-mysql-vitess.md), [Service discovery: client vs server](../architecture/2026-11-06-thecodinggopher-service-discovery-client-vs-server.md)

### Rollouts and GitOps
- Rolling updates replace pods in batches tuned by `maxUnavailable` and `maxSurge` and gated by readiness probes, so old and new versions serve together and API, message and schema changes must stay backward compatible. Blue-green trades double capacity for instant rollback; switch at the load balancer or mesh, not DNS. Separate deploy from release.
  Sources: [Deployment patterns: 10 strategies](../devops-observability/2026-11-10-designgurus-deployment-patterns-10-strategies.md), [Blue-green deployment](../devops-observability/2026-12-10-betterengineers-blue-green-deployment-zero-downtime.md), [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md)
- GitOps makes Git the source of truth: CI builds an image and commits the new tag; an in-cluster agent (ArgoCD) pulls and reconciles, and its sync policy either reports drift or self-heals manual `kubectl` edits. Rollback is a Git revert.
  Sources: [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)
- ArgoCD's parts: API server (UI/CLI entry, auth), repo server (renders Helm, Kustomize or plain YAML in isolation because rendering is CPU-heavy and can fail), application controller (a StatefulSet diffing desired and live state), Redis as a disposable cache, and a notifications controller for OutOfSync and failure alerts.
  Sources: [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)

### Scaling, utilisation and cost
- Autoscaling reacts in minutes, so keep spare capacity for known peaks; during a retry storm, cut load instead of adding pods, since cold new instances get swamped too.
  Sources: [10 scaling bottlenecks](../system-design/2026-10-15-designgurus-10-scaling-bottlenecks-backend.md), [Backend on-call guide](../devops-observability/2026-11-26-designgurus-backend-on-call-guide-12-incidents.md)
- Scale on the signal that reflects the work, not CPU: queue depth for LLM inference servers (e.g. via KEDA), consumer lag in time for slow Kafka consumers. Every pod added to a Kafka consumer group triggers a rebalance, so don't run consumers inside web workers that recycle often.
  Sources: [7 MoE routing strategies (serving checklist)](../ml-fundamentals/2026-11-07-avichawla-7-moe-routing-strategies.md), [Life of a request inside vLLM](../ai-engineering/2026-12-11-avichawla-life-of-one-request-inside-vllm.md), [Kafka for multi-agent systems](../kafka-messaging/2026-12-01-aiengineeringinsider-kafka-event-driven-multi-agent.md)
- Clusters are typically over-provisioned (one cited average: about 8% CPU and 20% memory utilisation). Fixes in the notes: policy-driven node pools with Karpenter instead of fixed EKS node groups (BMW, including opt-in Graviton capacity), bounded automatic right-sizing from eBPF telemetry, and per-workload cost attribution with OpenCost.
  Sources: [The New Stack 549](../ai-engineering/2026-12-05-thenewstack-weekly-549-semantic-layer.md), [BMW's Graviton migration](../cloud-aws/2026-11-02-hungrymindsdev-how-bmw-migrated-24m-cars.md), [The New Stack 547](../llm-usage/2026-11-21-thenewstack-weekly-547-81-billion.md), [Egress economics](../cloud-aws/2026-11-07-thebackenddevelopers-egress-economics-cloud-lock-in.md)
- Real memory problems often live in the app, not the platform: fixing a server-side cache config cut one Next.js pod from about 4.8 to 1.2 GiB. Memory leaks show as a sawtooth ending in OOM kills; grab a heap dump before restarting.
  Sources: [AWS emulator digest](../devops-observability/2026-11-16-hungrymindsdev-aws-emulator-fake-cloud.md), [Backend on-call guide](../devops-observability/2026-11-26-designgurus-backend-on-call-guide-12-incidents.md)

### Security
- Push-based CD keeps cluster credentials in CI beside every third-party action, so a compromised pipeline means a compromised cluster. Pull-based GitOps keeps credentials inside the cluster with scoped RBAC; a compromised CI can only change Git, which is reviewable.
  Sources: [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)
- After a managed-cluster breach, assume service-account tokens, kubeconfigs and Kubernetes Secrets are compromised and rotate all of them. Recovery means proving the attacker is out and full workflows work, not just that pods are up.
  Sources: [DWP offline: the next failure](../security/2026-11-27-secpro-dwp-offline-next-failure-keeps-arriving.md)
- Patching a runtime CVE means rebuilding images and replacing running workloads; updating a build file does not touch pods already running.
  Sources: [PHP crisis: five issues](../security/2026-11-06-secpro-five-issues-php-crisis.md)
- For untrusted code on Kubernetes (agent tool execution), the notes point at gVisor and microVM runtimes rather than plain containers; see the [Docker concept page](docker-containers.md).
  Sources: [The New Stack 545](../ai-engineering/2026-11-07-thenewstack-weekly-545-agent-night-shift.md)

## Common pitfalls
- Keeping anything you need on a pod's local filesystem. A replaced pod gets a new name, IP and empty disk; state belongs in a persistent volume, database or external cache. How your code handles startup, shutdown and health endpoints decides how it behaves here, so this is backend work, not only ops. Sources: [Kubernetes in 90 minutes: 40 core concepts](../kubernetes/2026-09-24-designgurus-kubernetes-40-core-concepts.md)
- Hand-editing live resources: the cluster drifts from Git and the next deploy reverts or fights the fix. Use GitOps with drift detection or self-heal. Sources: [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)
- Advertising pod IPs for stateful routing, which sends queries to the wrong pod after restarts. Use StatefulSet plus headless Service DNS names. Sources: [Service discovery for Kafka Streams](../kafka-messaging/2026-10-22-handsonkafka-lesson-70-service-discovery.md)
- Rolling deploys with non-backward-compatible APIs, events or schemas: for a few minutes old and new pods serve together. Sources: [Deployment patterns: 10 strategies](../devops-observability/2026-11-10-designgurus-deployment-patterns-10-strategies.md)
- Rolling out without readiness probes, so traffic reaches pods that are not ready. Sources: [Deployment patterns: 10 strategies](../devops-observability/2026-11-10-designgurus-deployment-patterns-10-strategies.md)
- Liveness probes that check the database. A database blip then restarts every pod at once. Liveness should check only the process; readiness should fail only for problems specific to that instance. Sources: [liveness, readiness and startup probes](../kubernetes/2026-12-13-thecodinggopher-liveness-readiness-startup-probes.md)
- Treating an ambassador sidecar as low-risk plumbing; it is on the request path and its outage is your outage. Sources: [Sidecar vs ambassador vs adapter](../kubernetes/2026-12-02-thecodinggopher-sidecar-ambassador-adapter.md)
- Autoscaling Kafka consumers on CPU or recycling them often, causing rebalance storms and duplicate work. Sources: [Kafka for multi-agent systems](../kafka-messaging/2026-12-01-aiengineeringinsider-kafka-event-driven-multi-agent.md)
- Cluster-admin credentials stored in CI. Sources: [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)
- Requesting far more CPU and memory than pods use; the waste is invisible until someone attributes cost per workload. Sources: [The New Stack 549](../ai-engineering/2026-12-05-thenewstack-weekly-549-semantic-layer.md)

## Open questions
- The ArgoCD note is a teaser that stops before the reconciliation loop, sync waves, ApplicationSets and production concerns, so those parts are not covered. Sources: [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md)
- Big gaps in the archive: resource requests and limits (and how Node.js heap sizing interacts with a memory limit), probes beyond one explainer ([liveness, readiness and startup probes](../kubernetes/2026-12-13-thecodinggopher-liveness-readiness-startup-probes.md)), HPA configuration, PodDisruptionBudgets, graceful shutdown on SIGTERM during rolling deploys, Helm vs Kustomize, NetworkPolicies, and secrets management (Sealed Secrets, External Secrets with AWS Secrets Manager).
- The 8% CPU utilisation figure is from a weekly digest with no method given; treat as an order of magnitude. Sources: [The New Stack 549](../ai-engineering/2026-12-05-thenewstack-weekly-549-semantic-layer.md)
- Running Kafka itself on Kubernetes (Strimzi, rack-aware placement) is only mentioned as a follow-up, never explained. Sources: [Replication and ISR](../kafka-messaging/2026-10-16-handsonkafka-day-20-replication-isr.md)
- Worth testing yourself: kill a pod mid-request during a rolling update of a Node.js service and see whether in-flight requests fail without a preStop hook and SIGTERM handling.

## What to learn next
1. Get the mental model first: read [Kubernetes explained for busy engineers](../kubernetes/2026-11-14-bytebytego-kubernetes-explained-busy-engineers.md) and [Kubernetes in 90 minutes: 40 core concepts](../kubernetes/2026-09-24-designgurus-kubernetes-40-core-concepts.md), then [Docker vs Kubernetes](../docker-containers/2026-11-21-bytebytego-ep234-docker-vs-kubernetes.md).
2. On a local kind or minikube cluster, deploy a Node.js API as a Deployment plus Service plus Ingress, with readiness and liveness probes and graceful SIGTERM shutdown, and do a rolling update under load. Read [Deployment patterns: 10 strategies](../devops-observability/2026-11-10-designgurus-deployment-patterns-10-strategies.md).
3. Install ArgoCD, point it at a Git repo for that service and try drift with self-heal on and off. Read [GitOps: how ArgoCD works](../kubernetes/2026-10-26-systemdesignone-gitops-how-argocd-works.md).
4. Run a Kafka consumer as a Deployment, scale it up and down, and watch rebalances and lag; then run a stateful component as a StatefulSet with a headless Service. Read [Service discovery for Kafka Streams](../kafka-messaging/2026-10-22-handsonkafka-lesson-70-service-discovery.md).
5. Add a log-shipping sidecar and a Prometheus metrics endpoint, and decide whether you need an exporter (adapter) at all. Read [Sidecar vs ambassador vs adapter](../kubernetes/2026-12-02-thecodinggopher-sidecar-ambassador-adapter.md).
6. Map it all to AWS: EKS with Karpenter node pools, secrets from AWS Secrets Manager, cost per workload. Read [BMW's Graviton migration](../cloud-aws/2026-11-02-hungrymindsdev-how-bmw-migrated-24m-cars.md) and [AWS vs GCP vs Azure](../cloud-aws/2026-10-22-designgurus-aws-vs-gcp-vs-azure.md).
