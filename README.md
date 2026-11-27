# FDE Module 00.1 — Python Logic, Shell & Environment Setup

Reference repository for **Module 00.1** on [LearnAI.dev](https://learnai.dev).

## What's Inside

- `line_check.py` — CLI utility that counts non-empty UTF-8/UTF-8-BOM lines in a file, separates `stdout` from `stderr`, enforces `MAX_LINES_WARN` without failing on warnings, and returns honest exit codes (`0`, `1`, `2`).
- `.env.example` — Example environment configuration (`MAX_LINES_WARN=1000`).
- `.gitignore` — Excludes `.venv/`, `.env`, and Python cache artifacts.

## Setup & Usage

```bash
python3 -m venv .venv
source .venv/bin/activate

python line_check.py line_check.py
MAX_LINES_WARN=2 python line_check.py line_check.py
MAX_LINES_WARN=abc python line_check.py line_check.py
