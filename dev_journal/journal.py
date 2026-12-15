"""Storage for dev-journal entries.

Entries live in a single Markdown file so the journal stays readable
with any text editor and easy to version with Git.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

ENTRY_RE = re.compile(
    r"^## (?P<when>\d{4}-\d{2}-\d{2} \d{2}:\d{2})(?: \[(?P<tags>[^\]]*)\])?\n\n(?P<text>.+?)(?=\n## |\Z)",
    re.MULTILINE | re.DOTALL,
)


@dataclass
class Entry:
    when: datetime
    text: str
    tags: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        stamp = self.when.strftime("%Y-%m-%d %H:%M")
        tag_part = f" [{', '.join(self.tags)}]" if self.tags else ""
        return f"## {stamp}{tag_part}\n\n{self.text.strip()}\n"


def journal_path() -> Path:
    home = os.environ.get("DEV_JOURNAL_HOME")
    base = Path(home) if home else Path.home() / ".dev-journal"
    return base / "journal.md"


def add_entry(text: str, tags: list[str] | None = None,
              path: Path | None = None, when: datetime | None = None) -> Entry:
    text = text.strip()
    if not text:
        raise ValueError("entry text must not be empty")
    entry = Entry(when=when or datetime.now(), text=text,
                  tags=[t.strip().lower() for t in (tags or []) if t.strip()])
    target = path or journal_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as fh:
        if target.stat().st_size:
            fh.write("\n")
        fh.write(entry.to_markdown())
    return entry


def load_entries(path: Path | None = None) -> list[Entry]:
    target = path or journal_path()
    if not target.exists():
        return []
    content = target.read_text(encoding="utf-8")
    entries = []
    for match in ENTRY_RE.finditer(content):
        tags = [t.strip() for t in (match.group("tags") or "").split(",") if t.strip()]
        entries.append(Entry(
            when=datetime.strptime(match.group("when"), "%Y-%m-%d %H:%M"),
            text=match.group("text").strip(),
            tags=tags,
        ))
    return entries


def search_entries(query: str = "", tag: str | None = None,
                   path: Path | None = None) -> list[Entry]:
    query = query.strip().lower()
    results = []
    for entry in load_entries(path):
        if tag and tag.strip().lower() not in entry.tags:
            continue
        if query and query not in entry.text.lower():
            continue
        results.append(entry)
    return results
