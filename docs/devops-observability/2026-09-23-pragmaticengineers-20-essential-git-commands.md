---
title: "20 Essential Git Commands for Software Engineers: From Rookie to Pro"
source: "Pragmatic Engineers"
date: 2026-09-23
topic: devops-observability
tags: [git, version-control, developer-tools]
link: "https://pragmaticengineers.substack.com/p/20-essential-git-commands-for-software"
gmail_thread: "1a0ccd19f65d5da1"
---

## Summary

A beginner-to-intermediate reference of 20 Git commands grouped into five phases: setting up a repository, building commit history, branching and merging, syncing with remotes, and undoing mistakes and inspecting history, each with example invocations. (Not the Gergely Orosz newsletter; this is the separate "Pragmatic Engineers" publication.)

## Key takeaways

- Only `--amend` or rebase commits that have not been pushed to a shared branch; rewriting public history breaks collaborators.
- `git fetch` updates remote-tracking branches without touching your work; `git pull` is fetch plus merge into the current branch.
- `git add .` stages new and modified files in the current directory, `git add -A` stages all changes including deletions.
- Prefer `git switch` and `git restore` over the overloaded `git checkout` in modern Git.
- `git reset --soft HEAD~1` undoes the last commit but keeps its changes staged, `--mixed` (default) keeps them unstaged, `--hard` discards them; note the article loosely says `--soft` "unstages", which is not quite right.
- `git log --graph --oneline --all` gives a quick visual of all branches; `git stash` / `git stash pop` shelve unfinished work.

## Links

- [20 Essential Git Commands for Software Engineers](https://pragmaticengineers.substack.com/p/20-essential-git-commands-for-software) — The post itself (not read: from issue text).

## Packages and tools

- [Git](https://git-scm.com/) — Distributed version control system the commands belong to · area: devops-infra

## Worth learning next

- Interactive rebase, `git bisect` and `git reflog` for recovering from mistakes.

## Source

- Issue on the web: https://pragmaticengineers.substack.com/p/20-essential-git-commands-for-software
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0ccd19f65d5da1)
