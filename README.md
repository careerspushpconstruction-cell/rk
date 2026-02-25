# Daily Task Record Automation (Voice or Text)

This project automates daily task records from either:
- **Text input** (quick notes)
- **Voice transcript input** (from an audio file)

It converts free-form notes into a consistent daily report format.

## CLI quick start

```bash
python3 daily_task_record.py --text "fixed login bug; met design team; deployed release"
```

## Flask UI with database storage

The Flask app now stores each generated report in a **SQLite database**.

### Run locally

```bash
pip install -r requirements.txt
python3 flask_ui.py
```

Open `http://127.0.0.1:5000`.

### Configure database location

By default, records are stored in `daily_task_records.db` in the app working directory.
Set a custom path with `DATABASE_PATH`.

```bash
export DATABASE_PATH=/var/lib/daily-task-records/records.db
python3 flask_ui.py
```

## Production setup

Use Gunicorn behind a reverse proxy (Nginx, Caddy, etc.).

```bash
pip install -r requirements.txt
export DATABASE_PATH=/var/lib/daily-task-records/records.db
export PORT=5000

gunicorn --workers 2 --bind 0.0.0.0:${PORT} wsgi:app
```

### Recommended production notes
- Keep `DATABASE_PATH` on persistent storage.
- Run behind HTTPS via reverse proxy.
- Back up the SQLite database file regularly.
- Consider moving to PostgreSQL if you expect high concurrent write volume.

## Voice input

You can pass a WAV file to the CLI or UI. The app uses `speech_recognition` for transcription.

```bash
python3 daily_task_record.py --voice-file sample.wav
```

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

Open `http://127.0.0.1:5000`, enter task text, click **Generate report**, and verify:
- markdown is generated
- record appears in **Recent saved records**
