#!/usr/bin/env python3
"""Regenerate every index page from note frontmatter.

Usage: python3 scripts/build_index.py

Writes README.md, docs/index.md, docs/by-date.md, docs/tags.md and
docs/<topic>/index.md. Exits non-zero if a note has bad frontmatter.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# Order and display names of topic folders. Keep in sync with CONTRIBUTING.md.
TOPICS = {
    "nodejs": "Node.js & JavaScript runtime",
    "kafka-messaging": "Kafka & messaging",
    "kubernetes": "Kubernetes",
    "docker-containers": "Docker & containers",
    "cloud-aws": "Cloud & AWS",
    "devops-observability": "DevOps, CI/CD & observability",
    "system-design": "System design",
    "architecture": "Software architecture",
    "databases": "Databases",
    "backend-apis": "Backend, APIs & networking",
    "security": "Security",
    "ai-engineering": "AI engineering (building with LLMs)",
    "llm-usage": "Using LLMs & coding agents better",
    "ml-fundamentals": "ML fundamentals",
    "engineering-career": "Engineering leadership & career",
}

NOTE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$")
FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
LATEST_N = 30
# Folders under docs/ that hold pages, not notes.
NON_NOTE_DIRS = {"concepts"}


def load_notes():
    notes, errors = [], []
    for topic in TOPICS:
        folder = DOCS / topic
        folder.mkdir(parents=True, exist_ok=True)
        for path in sorted(folder.glob("*.md")):
            if path.name == "index.md":
                continue
            if not NOTE_RE.match(path.name):
                errors.append(f"{path}: file name does not match YYYY-MM-DD-source-slug.md")
                continue
            m = FM_RE.match(path.read_text(encoding="utf-8"))
            if not m:
                errors.append(f"{path}: missing frontmatter")
                continue
            try:
                fm = yaml.safe_load(m.group(1)) or {}
            except yaml.YAMLError as exc:
                errors.append(f"{path}: bad YAML ({exc})")
                continue
            missing = [k for k in ("title", "source", "date", "topic", "tags") if not fm.get(k)]
            if missing:
                errors.append(f"{path}: missing {', '.join(missing)}")
                continue
            if fm["topic"] != topic:
                errors.append(f"{path}: topic '{fm['topic']}' does not match folder '{topic}'")
                continue
            notes.append(
                {
                    "title": str(fm["title"]).strip(),
                    "source": str(fm["source"]).strip(),
                    "date": str(fm["date"]),
                    "topic": topic,
                    "tags": [str(t).strip().lower() for t in fm["tags"]],
                    "rel": f"{topic}/{path.name}",
                }
            )
    # Also flag notes dropped into unknown folders.
    for folder in DOCS.iterdir():
        if folder.is_dir() and folder.name not in TOPICS and folder.name not in NON_NOTE_DIRS and any(folder.glob("*.md")):
            errors.append(f"{folder}: folder is not in TOPICS")
    notes.sort(key=lambda n: (n["date"], n["title"]), reverse=True)
    return notes, errors


def row(n, prefix=""):
    tags = " ".join(f"`{t}`" for t in n["tags"])
    return f"| {n['date']} | [{n['title']}]({prefix}{n['rel']}) | {n['source']} | {tags} |"


TABLE_HEAD = "| Date | Note | Source | Tags |\n|---|---|---|---|"


def topic_table(by_topic, prefix):
    lines = ["| Topic | Notes | Latest |", "|---|---|---|"]
    for t, name in TOPICS.items():
        items = by_topic.get(t, [])
        latest = items[0]["date"] if items else "-"
        lines.append(f"| [{name}]({prefix}{t}/index.md) | {len(items)} | {latest} |")
    return "\n".join(lines)


def write(path: Path, text: str):
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def main():
    notes, errors = load_notes()
    if errors:
        print("Frontmatter problems:\n" + "\n".join(errors), file=sys.stderr)
        sys.exit(1)

    by_topic, by_tag = defaultdict(list), defaultdict(list)
    for n in notes:
        by_topic[n["topic"]].append(n)
        for t in n["tags"]:
            by_tag[t].append(n)

    span = f"{notes[-1]['date']} to {notes[0]['date']}" if notes else "none yet"
    intro = (
        "Personal knowledge base built from tech newsletters: one short note per useful issue, "
        "filed by topic. Focus: Node.js backend, Kafka, Kubernetes, Docker, cloud, "
        "system design, and using LLMs well.\n\n"
        f"**{len(notes)} notes** covering {span}."
    )

    # Topic pages
    for t, name in TOPICS.items():
        items = by_topic.get(t, [])
        body = [f"# {name}", "", f"{len(items)} notes, newest first.", "", TABLE_HEAD]
        body += [row(n, "../") for n in items]
        write(DOCS / t / "index.md", "\n".join(body))

    # By date
    body = ["# All notes by date", "", TABLE_HEAD] + [row(n) for n in notes]
    write(DOCS / "by-date.md", "\n".join(body))

    # Tags
    body = ["# Tags", ""]
    body.append(" · ".join(f"[{t}](#{t}) ({len(by_tag[t])})" for t in sorted(by_tag)))
    for t in sorted(by_tag):
        body += ["", f"## {t}", ""]
        body += [f"- {n['date']} [{n['title']}]({n['rel']})" for n in by_tag[t]]
    write(DOCS / "tags.md", "\n".join(body))

    # Site home
    latest = [row(n) for n in notes[:LATEST_N]]
    home = [
        "# Newsletter knowledge base", "", intro, "",
        "Start with the [reading queue](reading.md) (what to read next, ranked) and the "
        "[concept pages](concepts/index.md) (one synthesis page per topic).", "",
        "Use the search box at the top, or browse [by date](by-date.md) and [by tag](tags.md).", "",
        "## Topics", "", topic_table(by_topic, ""), "",
        f"## Latest {min(LATEST_N, len(notes))} notes", "", TABLE_HEAD, *latest,
    ]
    write(DOCS / "index.md", "\n".join(home))

    # Repo README
    latest = [row(n, "docs/") for n in notes[:LATEST_N]]
    readme = [
        "# Newsletter knowledge base", "", intro, "",
        "Start here: [reading queue](READING.md) (what to read next, ranked) · "
        "[concept pages](docs/concepts/index.md) (one synthesis page per topic) · "
        "wiki site: https://learn.omkaragrawal.dev", "",
        "Browse: [all notes by date](docs/by-date.md) · [tags](docs/tags.md) · "
        "conventions in [CONTRIBUTING.md](CONTRIBUTING.md).", "",
        "Search: GitHub's repo search (press `/` and choose \"in this repository\"), "
        "`grep -ri <term> docs/` locally, the wiki site's search box, or run the "
        "site locally with `pip install mkdocs-material && mkdocs serve`.", "",
        "## Topics", "", topic_table(by_topic, "docs/"), "",
        f"## Latest {min(LATEST_N, len(notes))} notes", "", TABLE_HEAD, *latest, "",
        "_This file is generated by `scripts/build_index.py`. Don't edit it by hand._",
    ]
    write(ROOT / "README.md", "\n".join(readme))
    print(f"Indexed {len(notes)} notes across {sum(1 for t in TOPICS if by_topic.get(t))} topics.")


if __name__ == "__main__":
    main()
