# grok-voice-notes

Record a voice memo, get **clean notes**. `grok-voice-notes` transcribes audio **locally** with Whisper, then asks xAI Grok to turn the rambling transcript into a Markdown note with a title, summary, key points and a to-do list.

## Features

- Local transcription with [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (audio stays on your machine)
- Works in English, Spanish and every other language Whisper supports
- Structured output: title, summary, key points, `- [ ]` action items, tags
- Markdown with YAML front matter, works with Obsidian and similar apps
- Also accepts `.txt` transcripts (e.g. phone dictation)
- Batch mode: `python -m voice_notes memos/*.m4a`

## Quick start

```bash
git clone https://github.com/lowemalone141-afk/grok-voice-notes
cd grok-voice-notes
pip install faster-whisper        # optional, for audio files
export XAI_API_KEY="your-key"
python -m voice_notes memo.m4a --out ~/Notes --lang en
```

## Example output

```markdown
---
title: Plan for the weekend build
created: 2026-12-05 18:30
tags: [minecraft, server]
---

# Plan for the weekend build

Ideas for upgrading the server spawn and adding a shop area.

## Action items
- [ ] Back up the world before the update
- [ ] Ask friends which shop items they want
```

## Configuration

| Variable | Default | Description |
|---|---|---|
| `XAI_API_KEY` | – | Your xAI API key from https://console.x.ai (required for Grok features) |
| `GROK_MODEL` | `grok-4` | Grok model to use |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | API base URL |
| `WHISPER_MODEL` | `base` | faster-whisper model size (`tiny`, `base`, `small`, `medium`) |

## Tests

```bash
pip install -r requirements.txt
pytest
```

All network/API calls are mocked in the tests, so no API key is needed.

## Roadmap

- [ ] Record directly from the microphone
- [ ] Watch a folder (e.g. iCloud Voice Memos export) automatically
- [ ] Daily digest of all notes

## License

MIT © 2026 Lowe Malone
