---
title: "VMs vs. Containers vs. MicroVMs"
source: "The Coding Gopher"
date: 2026-12-24
topic: docker-containers
tags: [containers, virtualization, microvms, firecracker, isolation, multi-tenancy]
link: "https://thecodinggopher.substack.com/p/vms-vs-containers-vs-microvms"
gmail_thread: "1a2a4b51ce8426b6"
---

## Summary

A from-the-silicon-up explanation of the three isolation models used in cloud infrastructure. It traces where a syscall lands in each (a dedicated guest kernel behind VT-x/AMD-V for VMs and MicroVMs, the shared host kernel for containers), explains why QEMU-based VMs boot slowly, how containers are just namespaced and cgrouped host processes, and how Firecracker-style MicroVMs keep hardware isolation while booting in about 125 ms. It ends with a decision guide and three practical notes on snapshots, gVisor and running containers inside VMs. Course promos and a CodeCrafters partner slot are mixed into the email.

## Key takeaways

- The whole trade-off comes down to one question: is the kernel shared, and how much virtual hardware is emulated on top. Containers share the host kernel across 300+ syscalls, so one kernel privilege-escalation bug (Dirty COW, Dirty Pipe) can break out to the host and every other container, even with seccomp and dropped capabilities.
- Rough numbers: traditional VM boots in 5 to 30 s with 150 to 500+ MB overhead; container 50 to 200 ms with near-zero overhead; MicroVM about 125 ms cold (under 5 ms from a memory snapshot) with under 5 MB overhead.
- Traditional VMs are slow because QEMU emulates a whole legacy PC (BIOS, PCI scan, VGA, floppy, IDE) in about 1.5M lines of C, and most VM-escape bugs live in that device-emulation code rather than in KVM.
- Firecracker is about 50K lines of Rust exposing only five devices (virtio-net, virtio-blk, virtio-vsock, serial console, a one-key i8042 controller for shutdown) and boots by loading an uncompressed kernel straight into guest memory, with no BIOS or bootloader.
- Containers are three kernel features: namespaces (what a process can see), cgroups (how much it can use) and OverlayFS (one shared read-only image plus a thin copy-on-write layer per container).
- Choose by trust: your own services on Kubernetes use containers on cloud VMs; untrusted or LLM-generated code, CI runners and multi-tenant serverless use MicroVMs (Firecracker, Cloud Hypervisor, Kata); Windows, legacy and long-lived stateful servers use traditional VMs.
- Serverless gets near-instant starts by snapshotting a booted VM with its runtime already initialised and resuming it with copy-on-write mmap; without `/dev/kvm` (no nested virtualization), gVisor's user-space kernel in Go intercepts syscalls instead.
- Managed Kubernetes (EKS, GKE) already uses VMs as the hard tenant boundary and containers inside them for packing.

## Links

- Learn System Design, Visually / System Design, Visually Explained — The author's animated system design course, bundled in an all-access lifetime offer (not read: from issue text; redirect-only link)
- CodeCrafters — Partner platform for rebuilding Redis, Git, Docker and Claude Code from scratch, offered at a discount (not read: from issue text; redirect-only link)

## Packages and tools

- [Firecracker](https://github.com/firecracker-microvm/firecracker) — AWS's Rust MicroVM monitor behind Lambda and Fargate; five virtio-style devices, direct kernel boot, token-bucket rate limiters on network and disk · area: devops-infra
- [Cloud Hypervisor](https://github.com/cloud-hypervisor/cloud-hypervisor) — Rust MicroVM monitor that adds selective PCI/VFIO passthrough, for example GPUs · area: devops-infra
- [Kata Containers](https://github.com/kata-containers/kata-containers) — Runs OCI containers inside lightweight VMs for hardware isolation with container tooling · area: devops-infra
- [gVisor](https://github.com/google/gvisor) — Google's user-space kernel in Go (the Sentry) that handles container syscalls without hardware virtualization · area: security
- [QEMU](https://www.qemu.org) — Full hardware emulator used with KVM for traditional VMs · area: devops-infra
- [containerd](https://github.com/containerd/containerd) — Container runtime listed as typical container tooling · area: devops-infra
- [Docker](https://www.docker.com) — Builds the OCI images that MicroVM platforms unpack and run · area: devops-infra

## Worth learning next

- Linux namespaces, cgroups v2 and seccomp profiles for hardening Docker containers that run your Node.js services.
- Sandboxing LLM-generated code: Firecracker or gVisor-based sandboxes versus plain containers.
- How Lambda SnapStart-style snapshot restore cuts cold starts for Node.js functions.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/vms-vs-containers-vs-microvms
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2a4b51ce8426b6)
