"""Local speech-to-text backends. Audio never leaves your computer for transcription."""
from __future__ import annotations

import os
from typing import Protocol


class Transcriber(Protocol):
    def transcribe(self, path: str) -> str: ...


class FasterWhisper:
    """Uses faster-whisper (pip install faster-whisper). Model via WHISPER_MODEL (default 'base')."""

    def __init__(self, model: str | None = None, language: str | None = None) -> None:
        from faster_whisper import WhisperModel  # imported lazily so tests don't need it
        self.model = WhisperModel(model or os.environ.get("WHISPER_MODEL", "base"), compute_type="int8")
        self.language = language

    def transcribe(self, path: str) -> str:
        segments, _info = self.model.transcribe(path, language=self.language)
        return " ".join(s.text.strip() for s in segments)


class TextFile:
    """Treat a .txt file as an existing transcript (handy for phone dictation exports)."""

    def transcribe(self, path: str) -> str:
        with open(path, encoding="utf-8") as f:
            return f.read()


def pick(path: str) -> Transcriber:
    return TextFile() if path.lower().endswith(".txt") else FasterWhisper()
