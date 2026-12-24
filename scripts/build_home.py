#!/usr/bin/env python3
"""Build the site home page (docs/index.md) and the repo README.md.

Usage: python3 scripts/build_home.py

Reads note frontmatter (via build_index.load_notes), READING.md for today's
picks and docs/packages/index.md for the package count. build_index.py and
build_reading.py both call this at the end, so running either keeps the home
page current. Don't edit docs/index.md or README.md by hand.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_index import BEYOND_TECH, TOPICS, load_notes  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = "https://learn.omkaragrawal.dev"
REPO = "Omkaragrawal/newsletters"
LATEST_SITE = 12
LATEST_README = 15
MAX_PICKS = 10

# Card text for each topic folder: (icon, short name, one line on what it covers).
CARDS = {
    "nodejs": (":material-nodejs:", "Node.js", "Releases, event loop and memory, npm supply chain, runtime tooling."),
    "backend-apis": (":material-api:", "Backend & APIs", "HTTP, gRPC, idempotency, resilience, webhooks and serialization."),
    "kafka-messaging": (":simple-apachekafka:", "Kafka & messaging", "Log model, delivery guarantees, outbox, consumers and schemas."),
    "databases": (":material-database-outline:", "Databases", "Storage engines, MVCC and isolation, indexes, replication, migrations."),
    "system-design": (":material-sitemap-outline:", "System design", "Estimates, caching, partitioning, consistency and case studies."),
    "architecture": (":material-vector-square:", "Architecture", "Modular monoliths, boundaries, DDD, microservice costs and migrations."),
    "kubernetes": (":simple-kubernetes:", "Kubernetes", "Clusters, workloads, Helm and platform engineering."),
    "docker-containers": (":simple-docker:", "Docker & containers", "Images, builds and local dev environments."),
    "cloud-aws": (":material-aws:", "Cloud & AWS", "Compute choices, networking, cost and managed data services."),
    "devops-observability": (":material-pipe:", "DevOps & observability", "Pipelines, deploys, infra as code, signals and incidents."),
    "security": (":material-shield-lock-outline:", "Security", "Auth, tenant isolation, vulnerability classes, supply chain."),
    "llm-usage": (":material-chat-processing-outline:", "Using LLMs better", "Prompting, context, coding agents and day-to-day workflows."),
    "ai-engineering": (":material-robot-outline:", "AI engineering", "RAG, agents, vector search, inference serving and evals."),
    "ml-fundamentals": (":material-brain:", "ML fundamentals", "Models, training and research papers explained."),
    "engineering-career": (":material-account-group-outline:", "Career & leadership", "Tech lead skills, management, interviews and career growth."),
    "investing-finance": (":material-finance:", "Investing & markets", "Investing, markets, fintech business and money."),
    "business-strategy": (":material-briefcase-outline:", "Business & startups", "Startups, strategy and the economics of tech."),
    "self-growth": (":material-sprout-outline:", "Self-growth & ideas", "Philosophy, habits, books and big ideas."),
    "relationships": (":material-heart-outline:", "Relationships", "Dating and relationships."),
}
# Topics shown first on the home page (his stack), then the rest in TOPICS order.
ORDER = ["nodejs", "backend-apis", "kafka-messaging", "databases", "system-design", "architecture",
         "kubernetes", "docker-containers", "cloud-aws", "devops-observability", "security",
         "llm-usage", "ai-engineering", "ml-fundamentals", "engineering-career"]

ENTRY_RE = re.compile(r"^- \[( |x|X)\] \[(.*?)\]\(docs/([^)]+\.md)\) · ([^·]+) · (\d{4}-\d{2}-\d{2}) · (.*)$")
SENT_RE = re.compile(r"\s*\(sent (\d{4}-\d{2}-\d{2})\)\s*$")


def todays_picks():
    """Unticked entries carrying the newest '(sent DATE)' mark in READING.md."""
    reading = ROOT / "READING.md"
    if not reading.exists():
        return None, []
    entries = []
    for line in reading.read_text(encoding="utf-8").splitlines():
        m = ENTRY_RE.match(line)
        if not m:
            continue
        rest = m.group(6)
        sent = SENT_RE.search(rest)
        why = SENT_RE.sub("", rest).strip()
        entries.append({"done": m.group(1).lower() == "x", "title": m.group(2), "rel": m.group(3),
                        "label": m.group(4).strip(), "date": m.group(5), "why": why,
                        "sent": sent.group(1) if sent else None})
    dates = sorted({e["sent"] for e in entries if e["sent"]})
    if not dates:
        return None, [e for e in entries if not e["done"]][:5]
    day = dates[-1]
    return day, [e for e in entries if e["sent"] == day and not e["done"]][:MAX_PICKS]


def count_packages():
    p = DOCS / "packages" / "index.md"
    if not p.exists():
        return 0
    return sum(1 for line in p.read_text(encoding="utf-8").splitlines() if line.startswith("- ["))


def esc(text: str) -> str:
    return text.replace("[", "(").replace("]", ")").replace("|", "/")


def card_topics(by_topic, beyond=False):
    out = ['<div class="grid cards" markdown>', ""]
    wanted = BEYOND_TECH if beyond else ORDER + [t for t in TOPICS if t not in ORDER and t not in BEYOND_TECH]
    for t in wanted:
        if t not in TOPICS or (beyond and not by_topic.get(t)):
            continue
        icon, name, blurb = CARDS.get(t, (":material-folder-outline:", TOPICS[t], ""))
        items = by_topic.get(t, [])
        meta = f"{len(items)} notes"
        if items:
            meta += f" · latest {items[0]['date']}"
        if (DOCS / "concepts" / f"{t}.md").exists():
            meta += f" · [concept page](concepts/{t}.md)"
        out += [f"-   {icon}{{ .lg }} **[{name}]({t}/index.md)**", "", "    ---", "",
                f"    {blurb}", "", f"    {meta}", "    {: .nb-meta }", ""]
    out += ["</div>"]
    return out


def card_picks(picks):
    out = ['<div class="grid cards" markdown>', ""]
    for p in picks:
        out += [f"-   :material-book-open-page-variant-outline: **[{esc(p['title'])}]({p['rel']})**", "",
                f"    {p['label']} · {p['date']}", "    {: .nb-meta }", "",
                f"    {esc(p['why'])}", "    {: .nb-why }", ""]
    out += ["</div>"]
    return out


def main():
    notes, errors = load_notes()
    if errors:
        print("Frontmatter problems:\n" + "\n".join(errors), file=sys.stderr)
        sys.exit(1)
    by_topic = defaultdict(list)
    for n in notes:
        by_topic[n["topic"]].append(n)
    n_topics = sum(1 for t in TOPICS if by_topic.get(t))
    n_sources = len({n["source"] for n in notes})
    n_pkgs = count_packages()
    span = f"{notes[-1]['date']} to {notes[0]['date']}" if notes else "none yet"
    day, picks = todays_picks()

    # ---------- docs/index.md ----------
    home = [
        "---",
        "title: Home",
        "hide:",
        "  - navigation",
        "  - toc",
        "---",
        "",
        "<!-- Generated by scripts/build_home.py. Don't edit by hand. -->",
        "",
        '<div class="nb-hero" markdown>',
        "",
        "# Learn from the newsletters",
        "",
        "Short notes from every useful tech newsletter issue, filed by topic: Node.js and backend, "
        "Kafka, databases, system design, Kubernetes, cloud, and using LLMs well. Each note has a "
        "summary, the key takeaways, every linked article and the packages it mentions.",
        "",
        '<div class="nb-stats">',
        f'<span class="nb-stat"><strong>{len(notes)}</strong>notes</span>',
        f'<span class="nb-stat"><strong>{n_topics}</strong>topics</span>',
        f'<span class="nb-stat"><strong>{n_sources}</strong>newsletters</span>',
        f'<span class="nb-stat"><strong>{n_pkgs}</strong>packages and tools</span>',
        f'<span class="nb-stat"><strong>{span.split(" to ")[0]}</strong>first note</span>',
        "</div>",
        "",
        "[Read today's picks](#read-today){ .md-button .md-button--primary } "
        "[Browse topics](#topics){ .md-button } "
        "[Reading queue](reading.md){ .md-button }",
        "",
        "Press <kbd>/</kbd> or <kbd>s</kbd> to search every note.",
        "{: .nb-hint }",
        "",
        "</div>",
        "",
    ]
    if picks:
        lead = (f"The picks sent on {day}. Tick them off in the [reading queue](reading.md) once read."
                if day else "The top of the [reading queue](reading.md).")
        home += ["## :material-fire: Read today { #read-today }", "", lead, "{: .nb-section-lead }", "",
                 *card_picks(picks), ""]
    home += ["## :material-shape-outline: Topics { #topics }", "",
             "Each topic has its notes, newest first, and a concept page that pulls the ideas together.",
             "{: .nb-section-lead }", "", *card_topics(by_topic), ""]
    if any(by_topic.get(t) for t in BEYOND_TECH):
        home += ["## :material-compass-outline: Beyond tech { #beyond-tech }", "",
                 "Notes from the non-technology newsletters: investing, business, self-growth and relationships.",
                 "{: .nb-section-lead }", "", *card_topics(by_topic, beyond=True), ""]
    home += ["## :material-new-box: Latest notes { #latest }", "",
             f"The newest {min(LATEST_SITE, len(notes))} notes. See [all notes by date](by-date.md) "
             "or [browse by tag](tags.md).", "{: .nb-section-lead }", "", '<div class="nb-latest" markdown>', ""]
    for n in notes[:LATEST_SITE]:
        name = CARDS.get(n["topic"], ("", TOPICS[n["topic"]], ""))[1]
        home.append(f"- **[{esc(n['title'])}]({n['rel']})**  ")
        home.append(f"  <span class=\"nb-meta\">{n['date']} · {esc(n['source'])} · {name}</span>")
    home += ["", "</div>", ""]
    home += ["## :material-compass-outline: More ways in", "", '<div class="grid cards" markdown>', "",
             f"-   :material-package-variant-closed:{{ .lg }} **[Packages & tools](packages/index.md)**", "",
             f"    Every library and tool the notes mention ({n_pkgs}), grouped by area.", "",
             "-   :material-lightbulb-on-outline:{ .lg } **[Concept pages](concepts/index.md)**", "",
             "    One synthesis page per topic, with every point linked to its notes.", "",
             "-   :material-calendar-month-outline:{ .lg } **[By date](by-date.md)**", "",
             "    Every note in one list, newest first.", "",
             "-   :material-tag-multiple-outline:{ .lg } **[Tags](tags.md)**", "",
             "    Jump straight to a subject such as caching, idempotency or agents.", "",
             "</div>"]
    (DOCS / "index.md").write_text("\n".join(home).rstrip() + "\n", encoding="utf-8")

    # ---------- README.md ----------
    def row(n):
        tags = " ".join(f"`{t}`" for t in n["tags"])
        return f"| {n['date']} | [{n['title']}](docs/{n['rel']}) | {n['source']} | {tags} |"

    readme = [
        "# Newsletter knowledge base",
        "",
        f"[![Read online](https://img.shields.io/badge/read_online-learn.omkaragrawal.dev-4f46e5?style=for-the-badge&logo=materialformkdocs&logoColor=white)]({SITE})",
        f"[![Publish wiki site](https://github.com/{REPO}/actions/workflows/pages.yml/badge.svg)](https://github.com/{REPO}/actions/workflows/pages.yml)",
        "",
        f"**Read it online at [learn.omkaragrawal.dev]({SITE})**: search, topic pages, today's picks and dark mode.",
        "",
        "Personal knowledge base built from tech newsletters: one short note per useful issue, filed by "
        "topic. Focus: Node.js backend, Kafka, Kubernetes, Docker, cloud, system design, and using LLMs well.",
        "",
        f"**{len(notes)} notes** from {n_sources} newsletters, covering {span}, plus {n_pkgs} packages and tools.",
        "",
        "Start here: [reading queue](READING.md) (what to read next, ranked) · "
        "[concept pages](docs/concepts/index.md) (one synthesis page per topic) · "
        "[packages and tools](docs/packages/index.md)",
        "",
        "Browse: [all notes by date](docs/by-date.md) · [tags](docs/tags.md) · "
        "conventions in [CONTRIBUTING.md](CONTRIBUTING.md).",
        "",
        "Search: the site's search box, GitHub's repo search (press `/` and choose \"in this repository\"), "
        "`grep -ri <term> docs/` locally, or run the site locally with "
        "`pip install mkdocs-material && mkdocs serve`.",
        "",
        "## Topics",
        "",
        "| Topic | Notes | Latest |",
        "|---|---|---|",
    ]
    for t, name in TOPICS.items():
        items = by_topic.get(t, [])
        readme.append(f"| [{name}](docs/{t}/index.md) | {len(items)} | {items[0]['date'] if items else '-'} |")
    readme += ["", f"## Latest {min(LATEST_README, len(notes))} notes", "",
               "| Date | Note | Source | Tags |", "|---|---|---|---|",
               *[row(n) for n in notes[:LATEST_README]], "",
               "_This file is generated by `scripts/build_home.py`. Don't edit it by hand._"]
    (ROOT / "README.md").write_text("\n".join(readme).rstrip() + "\n", encoding="utf-8")
    print(f"Home page and README: {len(notes)} notes, {len(picks)} picks"
          + (f" from {day}" if day else "") + ".", file=sys.stderr)


if __name__ == "__main__":
    main()
