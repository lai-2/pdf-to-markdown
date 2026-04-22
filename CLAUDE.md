# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
uv sync                          # install dependencies
uv run main.py                   # run the converter
uv run pyinstaller main.spec     # build dist/main.exe
```

## Architecture

Single-file CLI tool (`main.py`). It scans its own directory for `.pdf` files, converts each to Markdown via PyMuPDF (`fitz`), and writes `.md` files into `output/`.

The conversion uses block-level heuristics on `page.get_text("blocks")`:
- ALL CAPS block → `# heading`
- block shorter than 80 chars → `## subheading`
- everything else → plain paragraph

`main.spec` is the PyInstaller config for producing a one-file Windows EXE (`dist/main.exe`). The GitHub Actions workflow (`.github/workflows/release.yml`) runs on `windows-latest`, builds with that spec, and uploads the EXE to a GitHub Release when a `v*.*.*` tag is pushed.
