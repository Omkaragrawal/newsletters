---
title: "How Docker Works - A Deep Dive"
source: "The System Design Newsletter"
date: 2026-06-14
topic: docker-containers
tags: [docker, containers, linux-kernel, namespaces, containerd, oci]
link: "https://newsletter.systemdesign.one/p/how-do-docker-containers-work"
gmail_thread: "19ec5869d450d32f"
---

## Summary

Guest author Ayaan (a DevOps engineer) walks down the Docker runtime stack, from the CLI to the Linux kernel. The free part explains why containers replaced per-app VMs, the chain CLI → dockerd → containerd → containerd-shim → runc, the OCI standards that let images and runtimes interoperate, and the six Linux namespaces that give a container its isolated view of the system. The later sections (cgroups, image layers and OverlayFS, the full `docker run` path, networking, storage and limits) are for paid members and were cut from the email.

## Key takeaways

- The Docker CLI is a thin client: it turns commands into API calls on `/var/run/docker.sock`, so the daemon can be remote and other tools can call the same API.
- dockerd hands container lifecycle to containerd, and each container gets its own containerd-shim as parent; that is why containers keep running when dockerd or containerd restarts.
- runc (the OCI runtime) creates the namespaces and cgroups, sets up the filesystem, starts the process and exits; after that the container is just an ordinary Linux process.
- Kubernetes talks to containerd or other CRI runtimes, not Docker; OCI standards are why a Docker-built image runs unchanged on containerd, CRI-O or Podman.
- The six namespaces: PID (container's first process is PID 1), network (own interfaces, IP and ports, linked to the host by a veth pair), mount (own root filesystem on OverlayFS), UTS (own hostname), IPC (no shared memory across containers) and user (root inside maps to an unprivileged host user).
- PID 1 must forward signals and reap orphaned children; an app that doesn't do this as PID 1 leaves zombie processes, so use a small init or handle it in the app.
- Without user namespaces, root in the container is root on the host, so a container escape gives full host access; user namespaces are what make rootless containers possible.
- Namespaces control what a container can see; cgroups control what it can consume (CPU, memory).

## Packages and tools

- [Docker](https://github.com/docker/cli) — Developer CLI and daemon (dockerd) that wrap kernel isolation features into images, builds and a container workflow · area: devops-infra
- [containerd](https://github.com/containerd/containerd) — CNCF container runtime that manages image pulls, snapshots and container lifecycles over gRPC; used by Docker and Kubernetes · area: devops-infra
- [runc](https://github.com/opencontainers/runc) — Reference OCI runtime that creates namespaces and cgroups and starts the container process · area: devops-infra
- [Podman](https://github.com/containers/podman) — Daemonless, rootless-capable container engine that runs the same OCI images · area: devops-infra
- [CRI-O](https://github.com/cri-o/cri-o) — Lightweight Kubernetes CRI runtime for OCI containers · area: devops-infra

## Worth learning next

- Run `docker run` on a Node.js image and inspect it from the host (`ps`, `/proc/<pid>/ns`, `lsns`) to see the namespaces for yourself.
- Check how your Node.js containers handle PID 1: try `docker run --init` or tini and test SIGTERM handling for graceful shutdown on Kubernetes.
- Read up on cgroups v2 memory limits and how Node's heap size interacts with a container memory limit.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/how-do-docker-containers-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ec5869d450d32f)
