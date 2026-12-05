"""CLI: python -m voice_notes memo.m4a [--out ./notes] [--lang en]"""
from __future__ import annotations

import argparse
import sys

from .grok import GrokClient, GrokError
from .notes import make_note, save
from .transcribe import FasterWhisper, pick


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="voice-notes")
    p.add_argument("files", nargs="+", help="audio files (.m4a/.mp3/.wav) or .txt transcripts")
    p.add_argument("--out", default="notes")
    p.add_argument("--lang", help="force spoken language, e.g. en or es")
    a = p.parse_args(argv)
    client = GrokClient()
    for f in a.files:
        t = pick(f)
        if a.lang and isinstance(t, FasterWhisper):
            t.language = a.lang
        try:
            note = make_note(client, t.transcribe(f))
        except (GrokError, ValueError) as e:
            print(f"{f}: error: {e}", file=sys.stderr); return 1
        print(f"✔ {f} -> {save(note, a.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
