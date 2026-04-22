# pdf-to-markdown

Converts PDF files in the current directory to Markdown files using [PyMuPDF](https://pymupdf.readthedocs.io/).

## How it works

Place one or more `.pdf` files next to the executable (or `main.py`), run it, and the converted `.md` files will appear in an `output/` folder.

Text blocks are formatted with simple heuristics:
- ALL CAPS text → `# Heading`
- Short lines (< 80 chars) → `## Subheading`
- Everything else → plain paragraph

## Usage

### Download the pre-built EXE (Windows)

Grab the latest `pdf-to-markdown-*.exe` from the [Releases](../../releases) page, place it alongside your PDF files, and run it.

### Run from source

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run main.py
```

### Build the EXE locally

```bash
uv sync
uv run pyinstaller main.spec
# output: dist/main.exe
```

## Creating a release

Releases are built automatically by GitHub Actions when a version tag is pushed.

```bash
git tag v1.0.0
git push origin v1.0.0
```

The workflow builds `dist/main.exe` on `windows-latest` and uploads it to a GitHub Release named after the tag.

## Output

```
pdf-to-markdown.exe   ← run from here
report.pdf
invoice.pdf
output/
  report.md
  invoice.md
```

## Requirements

- [PyMuPDF](https://pymupdf.readthedocs.io/) — PDF parsing
- [PyInstaller](https://pyinstaller.org/) — EXE bundling
