---
title: "A Deep Dive into My Remote Development Setup"
source: "The Software Engineer Weekly (Kevin Naughton Jr.)"
date: 2026-04-19
topic: docker-containers
tags: [developer-workflow, ssh, vps, developer-experience, claude-code]
link: "https://www.thesweekly.com/p/a-deep-dive-into-my-remote-development"
gmail_thread: "19da67e1a76d1556"
---

## Summary

Kevin Naughton Jr. describes the remote-first development setup that follows from his "cattle, not pets" view of laptops: all real work lives on an always-on VPS, and every laptop, desktop and phone is a thin client. He covers locking the server down to SSH keys, an SSH config that auto-attaches to a tmux session, port forwarding for previewing web apps, Syncthing for offline work, and a one-line bootstrap script that rebuilds any new machine in about ten minutes.

## Key takeaways

- Put `RemoteCommand` in `~/.ssh/config` so `ssh <host>` attaches to an existing tmux dev session or creates one; with tmux on the server, a dropped connection or closed laptop lid kills nothing, and long Claude Code runs keep going while you are away.
- Disable password authentication on the VPS and accept only SSH keys from your own devices, because that one machine now holds your whole working life.
- Use SSH port forwarding to open services running on the VPS in your local browser as if they were on localhost.
- Syncthing mirrors files between clients and the VPS in the background, which answers the "what if I'm offline" objection: work locally on a plane and changes sync back when you reconnect.
- Keep a reproducible bootstrap script for dotfiles, Neovim, tmux and SSH keys so a lost or wiped laptop is a ten-minute inconvenience; a side benefit is developing in the same kind of Linux environment you deploy to.

## Links

- The post has no content links beyond the author's own sponsor and social links.

## Packages and tools

- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer that keeps sessions alive on the server across disconnects. · area: cli-terminal
- [Syncthing](https://syncthing.net/) — Peer-to-peer continuous file sync between machines. · area: devops-infra
- [Neovim](https://neovim.io/) — Terminal-based editor used over SSH. · area: cli-terminal
- [Hyprland](https://hyprland.org/) — Tiling Wayland compositor; the author binds one hotkey to open an SSH session to the VPS. · area: cli-terminal
- [Claude Code](https://code.claude.com) — Anthropic's coding agent, run inside tmux on the VPS so work continues while disconnected. · area: ai-llm

## Worth learning next

- Try a dev container or a small VPS as your main Node.js environment, with SSH keys only, tmux and port forwarding, and see what breaks in your workflow.
- Script your dotfiles and tool installs (or a devcontainer.json) so a new machine is ready in minutes.

## Source

- Issue on the web: https://www.thesweekly.com/p/a-deep-dive-into-my-remote-development
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19da67e1a76d1556)
