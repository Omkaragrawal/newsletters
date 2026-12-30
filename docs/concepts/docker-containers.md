---
title: "Docker & containers: concepts"
topic: docker-containers
updated: 2026-12-30
---

# Docker & containers

Coverage here is thin: only 3 notes sit in `docker-containers/`: two digests with short items and the free half of a virtualization crash course. This page therefore leans on 24 related notes from devops-observability, security, cloud-aws, ai-engineering, kafka-messaging (the Kafka courses use Docker Compose and Testcontainers as their lab) and a few other folders. It covers what a container actually is, building and shipping images, local and test environments, isolating untrusted code, and startup cost. Treat it as a map of what the archive touches, not a complete Docker guide.

## Key ideas

### What a container is
- Why containers exist: virtualization raised server utilisation from about 10-15% to 70-80% by making the VM the unit of isolation; containers moved that unit down to the process, starting in seconds with megabytes instead of minutes and gigabytes. A Linux VM takes 30-60 s to boot, almost all of it the guest OS boot that containers skip by sharing the host kernel.
  Sources: [Crash course: virtualization and containerization](../docker-containers/2026-09-28-designgurus-crash-course-virtualization-containerization.md)
- VMs underneath: Type 1 hypervisors run on bare metal (KVM, ESXi, Hyper-V, Xen behind older EC2) and serve production; Type 2 (VirtualBox, Parallels) run on a host OS for development. Hardware support (VT-x/AMD-V for CPU, nested page tables for memory) keeps the overhead low, and virtual disks are host files (QCOW2, VMDK), which is what makes snapshots and thin provisioning cheap.
  Sources: [Crash course: virtualization and containerization](../docker-containers/2026-09-28-designgurus-crash-course-virtualization-containerization.md)
- A container is not a virtual machine: it is an ordinary host process that the kernel isolates. Namespaces control what the process can see (process IDs, network, hostname, mounts); cgroups limit what it can use (CPU, memory, process count), which is what stops a fork bomb inside a container from taking down the host. The third piece is OverlayFS: one shared read-only image plus a thin copy-on-write layer per container.
  Sources: [DEV Digest: Docker namespaces](../docker-containers/2026-10-19-devto-dev-digest-docker-namespaces-mcp-flow-guard.md), [VMs vs containers vs microVMs](../docker-containers/2026-12-24-thecodinggopher-vms-vs-containers-vs-microvms.md)
- cgroup v2 is now the baseline: Kubernetes put cgroup v1 into maintenance mode in v1.31, and v2 (stable since v1.25) gives one unified hierarchy and better resource isolation. Check that hosts and base images assume v2.
  Sources: [Airbnb query replay digest](../databases/2026-10-12-hungrymindsdev-airbnb-db-migrations-production-traffic.md)
- Because containers share the host kernel, cgroup cpusets are also the tool for pinning work to CPUs on NUMA machines, and pinning without binding memory to the same node gains nothing.
  Sources: [NUMA-aware data structures](../backend-apis/2026-11-23-thebackenddevelopers-numa-aware-data-structures.md)

### Docker versus an orchestrator
- Docker packages an app with its runtime and config into an image and runs containers, usually on one host (Compose for several containers). Kubernetes takes over when you need scheduling across many machines, self-healing, rolling updates and traffic distribution. See the [Kubernetes concept page](kubernetes.md) for the orchestration side.
  Sources: [Docker vs Kubernetes](../docker-containers/2026-11-21-bytebytego-ep234-docker-vs-kubernetes.md)
- On AWS the same choice shows up as ECS (simpler, AWS-only), EKS (managed Kubernetes) and Fargate (serverless containers, the most mature of its kind). Lambda also accepts container images and now has a Node.js 26 base image.
  Sources: [AWS vs GCP vs Azure](../cloud-aws/2026-10-22-designgurus-aws-vs-gcp-vs-azure.md), [Node Weekly 649](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md)
- Don't reach for orchestration too early: at small scale one monolith and one database beat brokers, caches and Kubernetes because development speed dominates.
  Sources: [One backend, 10 architectures](../system-design/2026-12-09-designgurus-one-backend-10-architectures.md)

### Building and shipping images
- Build once, tag the image with the commit, and promote that same immutable artifact through every environment; rebuilding per environment ships something you did not test. Pin dependencies and cache layers for reproducible, fast builds.
  Sources: [Complete CI/CD guide](../devops-observability/2026-10-24-designgurus-complete-ci-cd-guide.md)
- Scan images (along with dependencies, secrets and IaC) in CI and produce an SBOM. Signed build attestations (in-toto, as Datadog does) let a deploy verify how an image was built.
  Sources: [Complete CI/CD guide](../devops-observability/2026-10-24-designgurus-complete-ci-cd-guide.md), [Supply-chain attestations](../architecture/2026-11-05-softwarearchitectureweekly-206-supply-chain-postgres-turning-point.md)
- The runtime inside an image is a dependency. Patching a vulnerable interpreter means rebuilding the image and replacing running workloads; editing a build file changes nothing already deployed.
  Sources: [PHP crisis: five issues](../security/2026-11-06-secpro-five-issues-php-crisis.md)
- Bake performance-critical native pieces into the image and fail at startup if they did not load: one ML team found a library silently falling back to a slow path because fused kernels were missing from the container.
  Sources: [98% GPU utilization, 6x speedup](../ml-fundamentals/2026-10-20-bytesizeddesign-98-percent-gpu-utilization-6x-speedup.md)
- Multi-architecture builds make CPU migrations safe: BMW extended its CI runners to build both x86 and Arm images so each service could move to Graviton on its own schedule.
  Sources: [BMW's Graviton migration](../cloud-aws/2026-11-02-hungrymindsdev-how-bmw-migrated-24m-cars.md)

### Containers for local labs and tests
- Docker Compose is the standard lab for distributed systems: the Kafka courses run three-broker clusters and two-worker Connect clusters in Compose to watch leader failover, ISR changes and task rebalancing.
  Sources: [Replication and ISR](../kafka-messaging/2026-10-16-handsonkafka-day-20-replication-isr.md), [Kafka Connect architecture](../kafka-messaging/2026-11-24-handsonkafka-kafka-connect-architecture.md)
- Use `docker kill`, not `docker stop`, to simulate a crash: stop sends SIGTERM and gives a graceful, cooperative shutdown, which is not what fault tolerance is about. Detection then waits for the session timeout, so poll for the outcome rather than sleeping a fixed time.
  Sources: [Distributed Connect deployment](../kafka-messaging/2026-12-08-handsonkafka-distributed-connect-deployment.md), [Streams state recovery](../kafka-messaging/2026-11-23-handsonkafka-engagement-scores-survive-crash.md)
- Claims about database or broker behaviour need the real thing in tests: Testcontainers starts a throwaway Postgres or Kafka per test run. The test pyramid's middle layer is integration tests against real dependencies in containers.
  Sources: [Sink connector development](../kafka-messaging/2026-12-01-handsonkafka-sink-connector-development.md), [Error handling and poison pills](../kafka-messaging/2026-11-03-handsonkafka-day-25-error-handling-poison-pills.md), [Complete CI/CD guide](../devops-observability/2026-10-24-designgurus-complete-ci-cd-guide.md)

### Isolation for untrusted code (agents and builds)
- Plain containers share the kernel, so they are a weak boundary for code you did not write. The options in the notes, from weaker to stronger: containers with command allowlists and path restrictions, gVisor (a user-space kernel, now under CNCF), and hardware-isolated microVMs (Google Cloud now offers a managed microVM service for agents; Firecracker is the usual comparison point).
  Sources: [The New Stack 545](../ai-engineering/2026-11-07-thenewstack-weekly-545-agent-night-shift.md), [Monthly Build Oct 2026: Cloud Run gVisor sandboxes](../cloud-aws/2026-10-06-googledev-monthly-build-october-2026.md), [The New Stack: gVisor to CNCF](../ai-engineering/2026-11-14-thenewstack-fable-52-gvisor-weekly.md), [Cheap intelligence radar](../ai-engineering/2026-10-25-thesequence-radar-958-cheap-intelligence.md), [Building an AI code assistant](../ai-engineering/2026-11-24-systemdesignone-how-to-build-ai-code-assistant.md)
- The whole trade-off is whether the kernel is shared and how much hardware is emulated. A container's boundary is the host kernel's 300+ syscalls, so one privilege-escalation bug (Dirty COW, Dirty Pipe) can reach the host and every neighbour even with seccomp and dropped capabilities. A traditional VM boots in 5-30 s with 150-500+ MB of overhead, mostly because QEMU emulates a whole legacy PC in about 1.5M lines of C, where most VM-escape bugs live. Firecracker keeps hardware isolation with about 50K lines of Rust and five devices, loading the kernel straight into guest memory: about 125 ms cold (under 5 ms from a memory snapshot) and under 5 MB overhead. Choose by trust: containers on VMs for your own services (managed Kubernetes already uses the VM as the tenant boundary), microVMs for untrusted or LLM-generated code, CI runners and multi-tenant serverless, gVisor where there is no `/dev/kvm`, and full VMs for Windows, legacy and long-lived stateful servers.
  Sources: [VMs vs containers vs microVMs](../docker-containers/2026-12-24-thecodinggopher-vms-vs-containers-vs-microvms.md)
- AWS now sells the microVM directly: Lambda MicroVMs (July 2026) run on the same Firecracker as every Lambda invocation, build from a Dockerfile, snapshot initialised memory and disk, and give each session its own HTTPS endpoint, suspending when idle and resuming in seconds for up to 8 hours. Rule of thumb: code that only reacts to events is a function; code that needs its own long-lived isolated machine per user or session (agent sandboxes, notebooks, CI builds) is a microVM, often launched by a function acting as control plane.
  Sources: [Lambda functions vs MicroVMs](../cloud-aws/2026-10-07-thecloudengineers-lambda-functions-vs-microvms.md)
- Sandbox rules for agent execution: one sandbox per task, destroyed afterwards, with no production credentials inside. Idle agent containers cost real money, so platforms snapshot idle agents and return workers to a pool.
  Sources: [650 tools, 36 layers of the agent stack](../ai-engineering/2026-10-25-aiengineeringinsider-650-tools-36-layers-agent-stack.md), [AI security weekly](../ai-engineering/2026-11-06-mlpills-weekly-dose-25-ai-security-new-era.md)
- Shared build hosts concentrate credentials: Railway's breach began with a build-sandbox escape. Their lesson is to run each build in a throwaway VM rather than a shared machine with sandboxes.
  Sources: [Railway hack lessons](../security/2026-11-20-pragmaticengineer-railway-hack-lessons.md)
- Runtime checks at the tool-call boundary matter even inside a sandbox: an audit of an MCP "flow guard" found several bypasses, fixed with stricter destination validation and error-state handling.
  Sources: [DEV Digest: Docker namespaces](../docker-containers/2026-10-19-devto-dev-digest-docker-namespaces-mcp-flow-guard.md)

### Startup cost
- Container cold start is often not the boot itself. For a 7B model on a scaled-to-zero GPU endpoint, scheduling the container and creating the CUDA context takes about 5 s, but moving roughly 14 GB of weights dominates (about 14 s from object storage at 1 GB/s, under 1 s from pinned host RAM). Measure your own per-phase breakdown.
  Sources: [Cold start in serverless GPU inference](../ai-engineering/2026-12-11-systemdr-cold-start-serverless-gpu-inference.md)
- Cheap, slow containers can become the bottleneck while expensive hardware waits: Nebius found agentic RL rollouts limited by container speed with GPUs idle.
  Sources: [The New Stack 545](../ai-engineering/2026-11-07-thenewstack-weekly-545-agent-night-shift.md)

## Common pitfalls
- Treating a container as a security boundary for untrusted code. Use gVisor or microVMs and keep credentials out. Sources: [The New Stack 545](../ai-engineering/2026-11-07-thenewstack-weekly-545-agent-night-shift.md), [Railway hack lessons](../security/2026-11-20-pragmaticengineer-railway-hack-lessons.md)
- Rebuilding images per environment, so production runs an artifact no test touched. Build once and promote. Sources: [Complete CI/CD guide](../devops-observability/2026-10-24-designgurus-complete-ci-cd-guide.md)
- Assuming a patched Dockerfile or dependency file means the fleet is patched. Rebuild and redeploy, then verify what is actually running. Sources: [PHP crisis: five issues](../security/2026-11-06-secpro-five-issues-php-crisis.md)
- Testing failover with `docker stop` and declaring victory; a graceful stop is not a crash. Sources: [Distributed Connect deployment](../kafka-messaging/2026-12-08-handsonkafka-distributed-connect-deployment.md)
- Mocking the database in tests that make claims about database behaviour. Use a real container. Sources: [Sink connector development](../kafka-messaging/2026-12-01-handsonkafka-sink-connector-development.md)
- Images that silently fall back to a slow code path when an optional native dependency is missing. Fail fast at startup. Sources: [98% GPU utilization, 6x speedup](../ml-fundamentals/2026-10-20-bytesizeddesign-98-percent-gpu-utilization-6x-speedup.md)

## Open questions
- No note covers Dockerfile craft for Node.js: multi-stage builds, slim or distroless base images, running as non-root, layer ordering for `npm ci` caching, or signal handling (PID 1 and graceful shutdown). These are the biggest gaps in this topic.
- No note covers container memory limits versus the Node.js heap (how V8 sizes its heap inside a cgroup limit) or OOM-kill diagnosis in containers; worth testing yourself.
- The two `docker-containers/` notes are digest summaries of other posts, so the namespace and cgroup explanation is second-hand and brief. Sources: [DEV Digest: Docker namespaces](../docker-containers/2026-10-19-devto-dev-digest-docker-namespaces-mcp-flow-guard.md), [Docker vs Kubernetes](../docker-containers/2026-11-21-bytebytego-ep234-docker-vs-kubernetes.md)
- gVisor vs Firecracker vs plain containers: one note now gives rough figures for containers (50-200 ms start, near-zero overhead) and Firecracker (about 125 ms cold, under 5 MB), but nothing measured for gVisor's syscall-interception cost on a real workload. Sources: [The New Stack 545](../ai-engineering/2026-11-07-thenewstack-weekly-545-agent-night-shift.md), [VMs vs containers vs microVMs](../docker-containers/2026-12-24-thecodinggopher-vms-vs-containers-vs-microvms.md)

## What to learn next
1. Recreate a container by hand with `unshare` and a cgroup v2 memory and pids limit, then compare with what `docker run --memory --pids-limit` sets. Start with [DEV Digest: Docker namespaces](../docker-containers/2026-10-19-devto-dev-digest-docker-namespaces-mcp-flow-guard.md).
2. Write a production Dockerfile for a Node.js API: multi-stage, slim base, non-root user, `npm ci` layer caching, and SIGTERM handling for graceful shutdown (not covered by the notes; use official docs).
3. Wire CI to build once, tag by commit, scan the image and generate an SBOM, then promote the same image to staging and production. Read [Complete CI/CD guide](../devops-observability/2026-10-24-designgurus-complete-ci-cd-guide.md).
4. Build a Docker Compose lab with Postgres, a 3-broker Kafka and your Node.js service, and use `docker kill` to test failure handling. Read [Replication and ISR](../kafka-messaging/2026-10-16-handsonkafka-day-20-replication-isr.md) and [Distributed Connect deployment](../kafka-messaging/2026-12-08-handsonkafka-distributed-connect-deployment.md).
5. Move integration tests to Testcontainers for Postgres and Kafka. Read [Sink connector development](../kafka-messaging/2026-12-01-handsonkafka-sink-connector-development.md).
6. Then move to orchestration on the [Kubernetes concept page](kubernetes.md), starting from [Docker vs Kubernetes](../docker-containers/2026-11-21-bytebytego-ep234-docker-vs-kubernetes.md).
