#!/usr/bin/env python3
"""Flask UI for daily task record automation with SQLite persistence."""

from __future__ import annotations

import os
import sqlite3
import tempfile
from datetime import datetime
from pathlib import Path

from flask import Flask, g, render_template, request

from daily_task_record import build_report, parse_tasks, transcribe_voice_file


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["DATABASE_PATH"] = os.environ.get("DATABASE_PATH", "daily_task_records.db")

    def get_db() -> sqlite3.Connection:
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE_PATH"])
            g.db.row_factory = sqlite3.Row
        return g.db

    def init_db() -> None:
        db = get_db()
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS task_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                input_source TEXT NOT NULL,
                raw_text TEXT NOT NULL,
                report_markdown TEXT NOT NULL
            )
            """
        )
        db.commit()

    def save_record(input_source: str, raw_text: str, report_markdown: str) -> None:
        db = get_db()
        db.execute(
            """
            INSERT INTO task_records (created_at, input_source, raw_text, report_markdown)
            VALUES (?, ?, ?, ?)
            """,
            (datetime.utcnow().isoformat(timespec="seconds"), input_source, raw_text, report_markdown),
        )
        db.commit()

    def recent_records(limit: int = 10) -> list[sqlite3.Row]:
        db = get_db()
        rows = db.execute(
            """
            SELECT id, created_at, input_source, raw_text, report_markdown
            FROM task_records
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return list(rows)

    @app.teardown_appcontext
    def close_db(_exc: object | None) -> None:
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.get("/")
    def index():
        init_db()
        return render_template(
            "index.html",
            report=None,
            error=None,
            raw_text="",
            records=recent_records(),
        )

    @app.post("/generate")
    def generate():
        init_db()
        text = (request.form.get("text") or "").strip()
        voice_file = request.files.get("voice_file")

        if not text and (voice_file is None or not voice_file.filename):
            return render_template(
                "index.html",
                report=None,
                raw_text=text,
                error="Please enter task text or upload a WAV voice file.",
                records=recent_records(),
            )

        try:
            if text:
                raw_text = text
                input_source = "text"
            else:
                input_source = "voice"
                suffix = Path(voice_file.filename).suffix or ".wav"
                with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
                    tmp.write(voice_file.read())
                    temp_path = Path(tmp.name)

                try:
                    raw_text = transcribe_voice_file(temp_path)
                finally:
                    temp_path.unlink(missing_ok=True)

            tasks = parse_tasks(raw_text)
            report = build_report(tasks)
            save_record(input_source, raw_text, report)

            return render_template(
                "index.html",
                report=report,
                raw_text=text,
                error=None,
                records=recent_records(),
            )
        except RuntimeError as exc:
            return render_template(
                "index.html",
                report=None,
                raw_text=text,
                error=str(exc),
                records=recent_records(),
            )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
