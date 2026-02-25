# Daily Task Record Automation (Voice or Text)

This project automates daily task records from either:
- **Text input** (quick notes)
- **Voice transcript input** (from an audio file)

It converts free-form notes into a consistent daily report format.

## CLI quick start

```bash
python3 daily_task_record.py --text "fixed login bug; met design team; deployed release"
```

Example output:

```markdown
# Daily Task Record - 2026-02-25

## Completed
- Fixed login bug
- Met design team
- Deployed release
```

## Flask UI (new)

Run a simple web UI to submit text or upload a WAV file and get a generated markdown report.

```bash
pip install Flask
python3 flask_ui.py
```

Then open: `http://127.0.0.1:5000`

## Voice input

You can pass a WAV file to the CLI or UI. The app uses `speech_recognition` for transcription.

```bash
pip install SpeechRecognition
python3 daily_task_record.py --voice-file sample.wav
```

If `speech_recognition` is not installed, the app shows a helpful message.

## Save CLI output to file

```bash
python3 daily_task_record.py --text "wrote docs; code review" --output today.md
```

## How to test

### 1) Run unit tests

```bash
python3 -m unittest discover -s tests -v
```

### 2) Manual CLI smoke test

```bash
python3 daily_task_record.py --text "fixed login bug; met design team; deployed release"
```

### 3) Manual Flask UI test

```bash
python3 flask_ui.py
```

Open `http://127.0.0.1:5000`, enter task text, click **Generate report**, and verify markdown output appears.
