---
title: "30 Git Commands Every Engineer Should Know (And the Mental Model Behind Them)"
source: "System Design Nuggets"
date: 2026-10-23
topic: devops-observability
tags: [git, tooling, developer-productivity]
link: "https://designgurus.substack.com/p/30-git-commands-every-engineer-should"
gmail_thread: "1a169302425b0382"
---

## Summary

The post argues that most Git anxiety comes from memorising commands without the underlying model, and builds that model first. Git stores snapshots, not diffs, in a content-addressed object database of blobs, trees, commits and tags, and a branch is just a movable pointer to a commit. Every change moves through three areas: the working directory, the staging area (index) and the repository. The email then walks through the daily commands in workday order; the later parts on branching strategies, recovery and advanced tools are cut off in the email.

## Key takeaways

- Objects are named by the hash of their content, and a commit's hash covers its tree and parents, so rewriting any commit changes every hash after it.
- Branches and HEAD are cheap pointers; merge, rebase, reset and fast-forward all just move pointers or create commits, and deleting a branch removes only the label.
- Use git add -p to stage individual hunks and build small, single-purpose commits whose messages explain why.
- Read git diff (unstaged) and git diff --staged before committing to catch debug code and stray files; make git status a reflex.
- git commit --amend rewrites the last commit, so only amend before it has been shared.
- Adding a tracked file to .gitignore does nothing until you run git rm --cached; a committed secret must be rotated, because removing it from history does not undo exposure.

## Links

- [30 Git Commands Every Engineer Should Know (And the Mental Model Behind Them)](https://designgurus.substack.com/p/30-git-commands-every-engineer-should) — The article itself, which has no outbound content links. It builds Git's snapshot and pointer model first and then walks through everyday commands; the free part ends at the start of the branching section, with workflows and recovery behind the paywall.

## Packages and tools

- [Git](https://git-scm.com/) — Distributed version control system; the article covers its object model and commands such as add -p, diff --staged, commit --amend, rm --cached, bisect, reflog, revert, reset, stash and cherry-pick · area: cli-terminal

## Worth learning next

- Trunk-based development versus Gitflow for teams deploying services to Kubernetes
- git bisect for finding the commit that introduced a regression
- Recovering from mistakes with git reflog, revert and reset

## Source

- Issue on the web: https://designgurus.substack.com/p/30-git-commands-every-engineer-should
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a169302425b0382)
