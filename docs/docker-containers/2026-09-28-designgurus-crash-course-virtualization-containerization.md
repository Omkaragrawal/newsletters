---
title: "A Crash Course on Virtualization and Containerization [2026 Edition]"
source: "System Design Nuggets"
date: 2026-09-28
topic: docker-containers
tags: [virtualization, containers, docker, hypervisors, system-design-interview]
link: "https://designgurus.substack.com/p/a-crash-course-on-virtualization"
gmail_thread: "1a0e5a8c66f99735"
---

## Summary

A crash course on why virtualization and containerization exist and how they work underneath, aimed at system design interviews. Free preview only: the email covers the virtualization half (the utilisation problem, hypervisors, Type 1 vs Type 2, CPU, memory, storage and network virtualization, and the VM boot process) and stops before the container, Docker and Kubernetes sections.

## Key takeaways

- Virtualization raised server utilisation from about 10-15% to 70-80% by making the VM, not the physical machine, the unit of isolation; containers then made the process the unit, starting in seconds with megabytes instead of minutes and gigabytes.
- Type 1 (bare-metal) hypervisors run directly on hardware (ESXi, Hyper-V, Xen behind older EC2, KVM in Linux) and are used in production; Type 2 (VirtualBox, Parallels, Workstation) run on a host OS and suit development.
- CPU virtualization relies on Intel VT-x/AMD-V: guests run in non-root mode, privileged instructions trigger a VM exit to the hypervisor and a VM entry back.
- Memory virtualization uses Extended/Nested Page Tables for a hardware second-level translation (guest physical → host physical), replacing costly shadow page tables.
- Virtual disks are files on the host (VMDK, VHD, QCOW2), enabling snapshots and thin provisioning; a vSwitch handles VM-to-VM and VM-to-network traffic.
- A Linux VM takes 30-60 s to boot, dominated by the guest OS boot, which is the main cost containers avoid by sharing the host kernel.

## Links

- [A Crash Course on Virtualization and Containerization](https://designgurus.substack.com/p/a-crash-course-on-virtualization) — The post itself (paywalled after the virtualization section).

## Worth learning next

- Linux namespaces and cgroups: what actually isolates a Docker container from the host.
- MicroVMs (Firecracker, used by Lambda and Fargate) as the middle ground between VMs and containers.

## Source

- Issue on the web: https://designgurus.substack.com/p/a-crash-course-on-virtualization
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e5a8c66f99735)
