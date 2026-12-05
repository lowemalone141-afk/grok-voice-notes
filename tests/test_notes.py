import datetime as dt
import json

import pytest

from voice_notes.notes import make_note, save, slugify
from voice_notes.transcribe import TextFile, pick


class Fake:
    def __init__(self, reply):
        self.reply = reply

    def ask(self, prompt, **kw):
        return self.reply


REPLY = json.dumps({"title": "Buy milk & book dentist", "summary": "Errands for tomorrow.",
                    "key_points": ["Milk is out"], "action_items": ["Buy milk", "Book dentist"], "tags": ["errands"]})
NOW = dt.datetime(2026, 12, 5, 18, 30)


def test_make_note_and_markdown():
    note = make_note(Fake(REPLY), "um so I need milk and uh the dentist", NOW)
    md = note.to_markdown()
    assert note.action_items == ["Buy milk", "Book dentist"]
    assert "- [ ] Buy milk" in md and "created: 2026-12-05 18:30" in md
    assert "dentist" in md  # transcript included


def test_non_json_reply_fallback():
    note = make_note(Fake("just text"), "hello", NOW)
    assert note.summary == "just text"


def test_empty_transcript():
    with pytest.raises(ValueError):
        make_note(Fake(REPLY), "   ")


def test_slugify_accents():
    assert slugify("Café Niño & Résumé") == "cafe-nino-resume"


def test_save(tmp_path):
    p = save(make_note(Fake(REPLY), "x", NOW), tmp_path)
    assert p.name == "2026-12-05-buy-milk-book-dentist.md"


def test_textfile_transcriber(tmp_path):
    f = tmp_path / "memo.txt"
    f.write_text("hej")
    assert isinstance(pick(str(f)), TextFile)
    assert pick(str(f)).transcribe(str(f)) == "hej"
