---
title: "I Trapped Myself in Arch Linux for 365 Days. Here's Why I'm Never Leaving."
source: "The Software Engineer Weekly (Kevin Naughton Jr.)"
date: 2026-04-12
topic: engineering-career
tags: [linux, developer-productivity, developer-tools, career-growth]
link: "https://www.thesweekly.com/p/i-trapped-myself-in-arch-linux-for"
gmail_thread: "19d821a987c01a22"
---

## Summary

Kevin Naughton Jr. looks back on a year of daily-driving Arch Linux on an old ThinkPad he bought to tinker with. He argues that installing and configuring Arch teaches the layers of the stack (disks, kernel, display protocols) far faster than using macOS, that a machine tuned to your own workflow makes you work with more intent, and that developing on the same OS you deploy to makes servers familiar rather than mysterious. The biggest change was treating his laptop as "cattle, not pets": version-controlled dotfiles, setup scripts, remote development over SSH and file syncing mean any machine can pick up where he left off. The opening plug for his cross-posting product and the closing links are left out.

## Key takeaways

- Make your laptop disposable: dotfiles in git managed with GNU Stow, a setup script that rebuilds a new machine in under 10 minutes, coding on a persistent cloud machine over SSH, and Syncthing for files, so a lost or broken laptop costs nothing.
- Most code ships to Linux servers, so daily use of Linux builds intuition for systemd, permissions and package management that pays off when debugging production.
- Tinkering (swapping RAM and SSD, building an OS install by hand) rekindles the curiosity that drives an engineering career and teaches how computers actually work.
- A minimal, personally configured environment removes friction you'd otherwise accept, which the author says makes him want to be at his desk more.

## Packages and tools

- [Arch Linux](https://archlinux.org/) — Minimal, rolling-release Linux distribution configured from scratch. · area: devops-infra
- [GNU Stow](https://www.gnu.org/software/stow/) — Symlink manager used to version-control and deploy dotfiles. · area: cli-terminal
- [Syncthing](https://syncthing.net/) — Peer-to-peer continuous file sync across devices. · area: utilities

## Worth learning next

- Put your shell, editor and git config into a dotfiles repo with a bootstrap script, then test it on a fresh VM or container.
- Learn systemd units, journald and Linux permissions well enough to run and debug a Node.js service without Docker.

## Source

- Issue on the web: https://www.thesweekly.com/p/i-trapped-myself-in-arch-linux-for
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d821a987c01a22)
