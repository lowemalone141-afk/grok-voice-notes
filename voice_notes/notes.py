"""Turn a raw transcript into structured Markdown notes with Grok."""
from __future__ import annotations

import datetime as dt
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from .grok import GrokClient

SYSTEM = ("You turn messy voice memo transcripts into clean notes. Respond with JSON only: "
          '{"title": str, "summary": str, "key_points": [str], "action_items": [str], "tags": [str]}. '
          "Keep the transcript's language. Do not invent content.")


@dataclass
class Note:
    title: str
    summary: str
    key_points: list[str] = field(default_factory=list)
    action_items: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    transcript: str = ""
    created: str = ""

    def to_markdown(self) -> str:
        lines = ["---", f"title: {self.title}", f"created: {self.created}",
                 f"tags: [{', '.join(self.tags)}]", "---", "", f"# {self.title}", "", self.summary, ""]
        if self.key_points:
            lines += ["## Key points", *[f"- {p}" for p in self.key_points], ""]
        if self.action_items:
            lines += ["## Action items", *[f"- [ ] {a}" for a in self.action_items], ""]
        lines += ["<details><summary>Transcript</summary>", "", self.transcript.strip(), "", "</details>", ""]
        return "\n".join(lines)


def slugify(text: str) -> str:
    import unicodedata
    text = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:60] or "note"


def make_note(client: GrokClient, transcript: str, now: dt.datetime | None = None) -> Note:
    if not transcript.strip():
        raise ValueError("empty transcript")
    raw = client.ask(transcript, system=SYSTEM, temperature=0.2)
    m = re.search(r"\{.*\}", raw, re.S)
    data = json.loads(m.group(0)) if m else {"title": "Voice note", "summary": raw}
    now = now or dt.datetime.now()
    return Note(title=data.get("title", "Voice note"), summary=data.get("summary", ""),
                key_points=list(data.get("key_points", [])), action_items=list(data.get("action_items", [])),
                tags=list(data.get("tags", [])), transcript=transcript, created=now.strftime("%Y-%m-%d %H:%M"))


def save(note: Note, out_dir: str | Path) -> Path:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{note.created[:10]}-{slugify(note.title)}.md"
    path.write_text(note.to_markdown(), encoding="utf-8")
    return path
