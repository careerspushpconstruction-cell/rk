#!/usr/bin/env python3
"""Automate daily task records from text or voice transcript."""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path
from typing import Iterable, List


SEPARATOR_PATTERN = re.compile(r"[\n;,]+")


def normalize_task(task: str) -> str:
    """Normalize a task line into sentence-style bullet text."""
    task = task.strip().strip("-•*")
    if not task:
        return ""

    task = re.sub(r"\s+", " ", task)
    return task[:1].upper() + task[1:]


def parse_tasks(raw_text: str) -> List[str]:
    """Split free-form input into task bullets."""
    candidates = SEPARATOR_PATTERN.split(raw_text)
    tasks = [normalize_task(item) for item in candidates]
    return [task for task in tasks if task]


def build_report(tasks: Iterable[str], date: dt.date | None = None) -> str:
    """Build markdown report content."""
    day = date or dt.date.today()
    lines = [f"# Daily Task Record - {day.isoformat()}", "", "## Completed"]

    task_list = list(tasks)
    if not task_list:
        lines.append("- No tasks recorded")
    else:
        for task in task_list:
            lines.append(f"- {task}")

    return "\n".join(lines) + "\n"


def transcribe_voice_file(path: Path) -> str:
    """Transcribe a WAV file using speech_recognition when available."""
    try:
        import speech_recognition as sr
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(
            "Voice transcription requires the 'speech_recognition' package. "
            "Install it with: pip install SpeechRecognition"
        ) from exc

    recognizer = sr.Recognizer()
    with sr.AudioFile(str(path)) as source:
        audio = recognizer.record(source)

    try:
        return recognizer.recognize_google(audio)
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(f"Unable to transcribe voice input: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Automate daily task records from voice or text input."
    )
    parser.add_argument("--text", help="Free-form task text (e.g. 'task1; task2')")
    parser.add_argument("--voice-file", type=Path, help="Path to WAV file for transcription")
    parser.add_argument("--output", type=Path, help="Write report to a markdown file")

    args = parser.parse_args()

    if not args.text and not args.voice_file:
        parser.error("Provide either --text or --voice-file")

    raw_text = args.text or ""

    if args.voice_file:
        raw_text = transcribe_voice_file(args.voice_file)

    tasks = parse_tasks(raw_text)
    report = build_report(tasks)

    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Saved daily task report to {args.output}")
    else:
        print(report)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
