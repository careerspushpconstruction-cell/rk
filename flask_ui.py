#!/usr/bin/env python3
"""Flask UI for daily task record automation."""

from __future__ import annotations

import tempfile
from pathlib import Path

from flask import Flask, render_template, request

from daily_task_record import build_report, parse_tasks, transcribe_voice_file


app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html", report=None, error=None, raw_text="")


@app.post("/generate")
def generate():
    text = (request.form.get("text") or "").strip()
    voice_file = request.files.get("voice_file")

    if not text and (voice_file is None or not voice_file.filename):
        return render_template(
            "index.html",
            report=None,
            raw_text=text,
            error="Please enter task text or upload a WAV voice file.",
        )

    try:
        if text:
            raw_text = text
        else:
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

        return render_template(
            "index.html",
            report=report,
            raw_text=text,
            error=None,
        )
    except RuntimeError as exc:
        return render_template(
            "index.html",
            report=None,
            raw_text=text,
            error=str(exc),
        )


if __name__ == "__main__":
    app.run(debug=True)
