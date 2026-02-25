# Daily Task Record Automation (Voice or Text)

This project helps you create a daily task report from:
- **Text input** (quick notes)
- **Voice input** (`.wav` file, optional)

It includes:
- A **CLI app** (`daily_task_record.py`)
- A **Flask web UI** (`flask_ui.py`)
- **SQLite database storage** for web-generated records

---

## Beginner setup in VS Code (step-by-step)

> These steps are written for beginners. Follow in order.

### 1) Install prerequisites

- **Python 3.10+**
- **VS Code**
- VS Code extension: **Python** (by Microsoft)

### 2) Open project in VS Code

1. Open VS Code.
2. Click **File → Open Folder...**
3. Select this project folder.

### 3) Open terminal in VS Code

- Click **Terminal → New Terminal**.
- All commands below run in this terminal.

### 4) Create a virtual environment

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 5) Install dependencies

```bash
pip install -r requirements.txt
```

### 6) Run tests

```bash
python -m unittest discover -s tests -v
```

If Flask is not installed, Flask tests will be skipped.

---

## Run the app in VS Code

### Option A: Run CLI (quick text)

```bash
python daily_task_record.py --text "fixed login bug; met design team; deployed release"
```

### Option B: Run Web UI (recommended for beginners)

```bash
python flask_ui.py
```

Then open:

- `http://127.0.0.1:5000`

In the page:
1. Type tasks (or upload `.wav`)
2. Click **Generate report**
3. See output + saved records

---

## Where data is stored

- Web UI saves records in SQLite file:
  - default: `daily_task_records.db` (project folder)
- Change DB path with env var `DATABASE_PATH`

### Example (macOS/Linux)

```bash
export DATABASE_PATH=/absolute/path/records.db
python flask_ui.py
```

### Example (Windows PowerShell)

```powershell
$env:DATABASE_PATH="C:\path\to\records.db"
python flask_ui.py
```

---

## VS Code one-click run (already included)

This repo includes:
- `.vscode/launch.json` (debug/run buttons)
- `.vscode/tasks.json` (terminal tasks)

In VS Code:
1. Open **Run and Debug** panel
2. Choose:
   - **Run Flask UI**
   - **Run CLI sample**
   - **Run tests**
3. Click ▶

---

## Production setup (simple)

Use Gunicorn:

```bash
export DATABASE_PATH=/var/lib/daily-task-records/records.db
export PORT=5000
gunicorn --workers 2 --bind 0.0.0.0:${PORT} wsgi:app
```

Recommended in production:
- Put database on persistent disk
- Run behind reverse proxy (Nginx/Caddy) with HTTPS
- Backup SQLite DB regularly

---

## Optional voice transcription

Install voice package (already in requirements):

```bash
pip install SpeechRecognition
```

CLI example:

```bash
python daily_task_record.py --voice-file sample.wav
```
