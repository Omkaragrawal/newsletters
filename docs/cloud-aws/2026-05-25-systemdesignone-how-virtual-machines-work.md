---
title: "How Virtual Machines Work - A Deep Dive"
source: "The System Design Newsletter (Neo Kim)"
date: 2026-05-25
topic: cloud-aws
tags: [virtualization, hypervisors, numa, cloud-infrastructure]
link: "https://newsletter.systemdesign.one/p/virtualization-architecture"
gmail_thread: "19e5e072da09d643"
---

## Summary

Issue #148 and part 1 of a new "DevOps Mastermind" series, written with guest author Ayaan, a DevOps engineer focused on Kubernetes and cloud infrastructure. It explains how one physical machine can run many isolated operating systems, the foundation every cloud VM sits on. The free part covers emulation versus virtualization, what a VM is, hypervisor types, full versus paravirtualization, hardware assistance (Intel VT-x, AMD-V), nested virtualization and CPU virtualization in depth. Memory, storage and network virtualization, VM boot, live migration and VMs versus containers are in the paid part.

## Key takeaways

- Emulation translates every instruction for different hardware (slow); virtualization exposes the same hardware and runs most instructions directly on the CPU, giving near-native speed, which is what makes thousands of VMs per data centre feasible.
- Type 1 (bare-metal) hypervisors such as ESXi, Hyper-V and KVM run directly on hardware and power clouds; Type 2 (hosted) ones such as VirtualBox run as apps on a host OS and add overhead.
- Full virtualization runs unmodified guests; paravirtualized guests know they are virtual and call the hypervisor directly, trading compatibility for speed.
- The guest OS is silently demoted below the hypervisor; a privileged instruction triggers a VM-exit to the hypervisor and a VM-entry back, each costing time, so minimising VM-exits is central to VM performance.
- vCPUs are time-sliced onto physical cores; CPU overcommit (say 32 vCPUs on 16 cores) works only while not all VMs are busy, otherwise contention appears as "noisy neighbour" slowdowns.
- On multi-socket servers (NUMA), a VM whose vCPUs and memory sit on different nodes pays a hidden latency cost; NUMA-aware scheduling keeps them together, which matters for databases and real-time workloads.
- Nested virtualization (a VM inside a VM, such as local Kubernetes in VMs) is fine for testing but each layer adds overhead, so avoid it in production.

## Packages and tools

- [KVM](https://linux-kvm.org/) — Linux kernel's Type 1 hypervisor, the basis of many cloud platforms. · area: devops-infra
- [VMware ESXi](https://www.vmware.com/) — Bare-metal enterprise hypervisor. · area: devops-infra
- [Microsoft Hyper-V](https://www.microsoft.com/windows-server) — Microsoft's Type 1 hypervisor. · area: devops-infra
- [VirtualBox](https://www.virtualbox.org/) — Oracle's hosted (Type 2) hypervisor for desktops. · area: devops-infra
- [VMware Workstation](https://www.vmware.com/) — Hosted desktop hypervisor. · area: devops-infra

## Worth learning next

- Compare how AWS Nitro (a lightweight KVM-based hypervisor with offload cards) reduces virtualization overhead for EC2.
- Then study how containers differ: shared host kernel with namespaces and cgroups instead of a hypervisor, the next step toward Docker and Kubernetes internals.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/virtualization-architecture
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e5e072da09d643)
