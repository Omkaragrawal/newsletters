#!/usr/bin/env python3
"""Build READING.md, a ranked reading queue covering every note.

Usage:
  python3 scripts/build_reading.py
      Rebuild READING.md (and its site copy docs/reading.md). Every note gets one entry at its rank. Ticks ([x])
      and "(sent YYYY-MM-DD)" marks already in READING.md are kept.

  python3 scripts/build_reading.py --pick 5 --new-since 2026-12-12 --mark-sent 2026-12-13
      Rebuild, then choose up to 5 picks for today's reading list, mark them
      "(sent 2026-12-13)" in READING.md and print them (one per line:
      rank, title, note path, why). Picks are unticked, unsent entries: first
      high-value notes dated on or after --new-since (priority groups 1-3),
      then the highest-ranked remaining entries, at most one per topic until
      every slot is tried, so the day's list is varied.

Ranking: priority group first (see GROUPS), then a substance score (deep
dives before news, digests and partial or teaser issues), then newest first.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
READING = ROOT / "READING.md"
SITE_COPY = DOCS / "reading.md"  # generated copy for the MkDocs site

# Priority groups, in reading order. Keep in sync with CONTRIBUTING.md.
GROUPS = [
    ("1. Core stack: Node.js, backend, Kafka, databases, system design, architecture",
     ["nodejs", "backend-apis", "kafka-messaging", "databases", "system-design", "architecture"]),
    ("2. Essentials alongside: Kubernetes, Docker, cloud, DevOps, security",
     ["kubernetes", "docker-containers", "cloud-aws", "devops-observability", "security"]),
    ("3. Using LLMs and coding agents better",
     ["llm-usage"]),
    ("4. AI engineering: building with LLMs",
     ["ai-engineering"]),
    ("5. Leadership, career and ML fundamentals",
     ["engineering-career", "ml-fundamentals"]),
    ("6. Beyond tech: investing, business, self-growth, relationships",
     ["investing-finance", "business-strategy", "self-growth", "relationships"]),
]
TOPIC_GROUP = {t: i for i, (_, topics) in enumerate(GROUPS) for t in topics}
TOPIC_LABEL = {
    "nodejs": "Node.js", "backend-apis": "Backend & APIs", "kafka-messaging": "Kafka & messaging",
    "databases": "Databases", "system-design": "System design", "architecture": "Architecture",
    "kubernetes": "Kubernetes", "docker-containers": "Docker", "cloud-aws": "Cloud & AWS",
    "devops-observability": "DevOps & observability", "security": "Security",
    "llm-usage": "Using LLMs", "ai-engineering": "AI engineering",
    "engineering-career": "Career & leadership", "ml-fundamentals": "ML fundamentals",
    "investing-finance": "Investing & finance", "business-strategy": "Business & strategy",
    "self-growth": "Self-growth", "relationships": "Relationships",
}
# Within group 1, Node.js and backend come slightly ahead (his main stack).
TOPIC_BONUS = {"nodejs": 2, "backend-apis": 1, "kafka-messaging": 1, "databases": 1}

NEWS_RE = re.compile(
    r"\b(weekly|roundup|pulse|last week|this week|digest|radar|news|issue #\d+|ep\s?\d+|"
    r"must-reads|what's new|recap)\b", re.I)
PARTIAL_RE = re.compile(r"\b(cut off|cut short|paywall|paywalled|free part|truncated|teaser)\b", re.I)
INTERVIEW_RE = re.compile(r"\binterview\b", re.I)
DEEP_RE = re.compile(
    r"\b(how .* works|deep dive|explained|internals|under the hood|design (a|an)|patterns?|"
    r"trade-?offs|guide|case study|from scratch|actually works|step by step)\b", re.I)

# Digest/news sources (by file-name source id), ranked below deep dives.
DIGEST_SOURCES = ("bytes-", "javascript-weekly-", "thenewstack-", "devto-", "tds-", "ipenewsletter-",
                  "thesequence-", "pragmaticengineer-pulse", "bytebytego-the-roundup", "bytebytego-ep")
# Node.js release and ecosystem news stays high: it is the reader's main stack.
NEWS_EXEMPT = ("node-weekly-",)

FM_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.S)
ENTRY_RE = re.compile(r"^- \[( |x|X)\] \[.*?\]\((docs/[^)]+\.md)\)(.*)$")
SENT_RE = re.compile(r"\(sent (\d{4}-\d{2}-\d{2})\)")


def load_notes():
    notes = []
    for path in sorted(DOCS.glob("*/2*.md")):
        m = FM_RE.match(path.read_text(encoding="utf-8"))
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        body = m.group(2)
        topic = fm.get("topic")
        if topic not in TOPIC_GROUP:
            continue
        notes.append({
            "path": path.relative_to(ROOT).as_posix(),
            "title": str(fm.get("title", path.stem)).strip(),
            "topic": topic,
            "date": str(fm.get("date")),
            "source": str(fm.get("source", "")),
            "body": body,
        })
    return notes


def first_takeaway(body: str) -> str:
    m = re.search(r"## Key takeaways\s*\n+\s*-\s+(.+)", body)
    text = m.group(1) if m else ""
    if not text:
        m = re.search(r"## Summary\s*\n+(.+)", body)
        text = m.group(1) if m else ""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)  # drop links
    text = text.replace("`", "").replace("|", "/").strip()
    text = text.replace("**", "").replace("*", "")
    # First sentence only; don't split on "e.g." or "i.e.".
    first = re.split(r"(?<!e\.g)(?<!i\.e)(?<=[a-z0-9)\]])\.\s+(?=[A-Z(\"'])", text, maxsplit=1)[0].rstrip(". ")
    if len(first) > 150:
        first = first[:147].rsplit(" ", 1)[0] + "..."
    return first


def score(n) -> int:
    s = 0
    t, b = n["title"], n["body"]
    summary = b.split("## Key takeaways")[0]
    src = Path(n["path"]).name[11:]
    if src.startswith(NEWS_EXEMPT):
        pass  # Node.js release news is core for this reader
    elif src.startswith(DIGEST_SOURCES) or NEWS_RE.search(t):
        s -= 4
    if PARTIAL_RE.search(summary):
        s -= 2
    if INTERVIEW_RE.search(t) and n["topic"] != "engineering-career":
        s -= 1
    if DEEP_RE.search(t):
        s += 2
    takeaways = len(re.findall(r"^- ", b.split("## Key takeaways")[-1].split("## Worth")[0], re.M))
    s += min(takeaways, 7) // 3
    s += TOPIC_BONUS.get(n["topic"], 0)
    return s


def ranked(notes):
    # group asc, score desc, date desc, title asc
    return sorted(notes, key=lambda n: (TOPIC_GROUP[n["topic"]], -score(n),
                                        -int(n["date"].replace("-", "")), n["title"].lower()))


def read_state():
    state = {}
    if READING.exists():
        for line in READING.read_text(encoding="utf-8").splitlines():
            m = ENTRY_RE.match(line)
            if m:
                sent = SENT_RE.search(m.group(3))
                state[m.group(2)] = {"done": m.group(1).lower() == "x",
                                     "sent": sent.group(1) if sent else None}
    return state


HEADER = """# Reading queue

Every note in this knowledge base, ranked by how much it helps right now.
Read from the top. Groups go in this order: core stack (Node.js, backend,
Kafka, databases, system design, architecture), then the essentials to learn
alongside (Kubernetes, Docker, cloud, DevOps, security), then using LLMs and
coding agents better, then AI engineering, then leadership, career and ML.
Within a group, deep dives come before news and digests, and newer before older.

**How it works**

- Tick an entry when you've read it: change `- [ ]` to `- [x]` (edit this file
  on GitHub, or ask Claude to mark it read).
- Each morning the daily run files new notes, slots them into this list at
  their rank, and posts up to 5 picks: new high-value issues first, then the
  next unticked entries from the top. It marks each pick it posts with
  `(sent YYYY-MM-DD)`.
- Ticked or already-sent entries are never posted again. Unticked sent ones
  stay here so you can come back to them.
- This file is rebuilt by `python3 scripts/build_reading.py`, which keeps your
  ticks and the sent marks. Don't reorder entries by hand.

"""


def render(notes, state):
    out = [HEADER]
    total = len(notes)
    done = sum(1 for n in notes if state.get(n["path"], {}).get("done"))
    out.append(f"**{total} notes**, {done} read.\n")
    by_group = {}
    for n in ranked(notes):
        by_group.setdefault(TOPIC_GROUP[n["topic"]], []).append(n)
    rank_no = 0
    for gi, (gname, _) in enumerate(GROUPS):
        items = by_group.get(gi, [])
        out.append(f"\n## {gname}\n\n{len(items)} notes.\n")
        for n in items:
            rank_no += 1
            st = state.get(n["path"], {})
            box = "x" if st.get("done") else " "
            sent = f" (sent {st['sent']})" if st.get("sent") else ""
            title = n["title"].replace("[", "(").replace("]", ")")
            why = first_takeaway(n["body"])
            out.append(f"- [{box}] [{title}]({n['path']}) · {TOPIC_LABEL[n['topic']]} · "
                       f"{n['date']} · {why}{sent}")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pick", type=int, default=0)
    ap.add_argument("--new-since", default=None)
    ap.add_argument("--mark-sent", default=None)
    args = ap.parse_args()

    notes = load_notes()
    state = read_state()
    picks = []
    if args.pick:
        if not args.mark_sent:
            sys.exit("--pick needs --mark-sent YYYY-MM-DD")
        order = ranked(notes)
        open_ = [n for n in order if not state.get(n["path"], {}).get("done")
                 and not state.get(n["path"], {}).get("sent")]
        if args.new_since:
            picks += [n for n in open_ if n["date"] >= args.new_since and TOPIC_GROUP[n["topic"]] <= 2
                      and score(n) >= 0][:args.pick]
        # Fill from the top, one per topic first so the day's list has variety,
        # then any remaining slots in plain rank order.
        for one_per_topic in (True, False):
            for n in open_:
                if len(picks) >= args.pick:
                    break
                if n in picks:
                    continue
                if one_per_topic and any(p["topic"] == n["topic"] for p in picks):
                    continue
                picks.append(n)
        for n in picks:
            state.setdefault(n["path"], {"done": False, "sent": None})["sent"] = args.mark_sent
    text = render(notes, state)
    READING.write_text(text, encoding="utf-8")
    # Site copy (generated, read-only): same list with links relative to docs/.
    site = text.replace("](docs/", "](").replace(
        "edit this file\n  on GitHub", "edit READING.md\n  on GitHub")
    SITE_COPY.write_text(site, encoding="utf-8")
    positions = {n["path"]: i + 1 for i, n in enumerate(ranked(notes))}
    for n in picks:
        print(f"{positions[n['path']]}\t{n['title']}\t{n['path']}\t{first_takeaway(n['body'])}")
    print(f"READING.md: {len(notes)} entries", file=sys.stderr)
    # Today's picks show on the site home, so rebuild it too.
    import build_home
    build_home.main()


if __name__ == "__main__":
    main()
