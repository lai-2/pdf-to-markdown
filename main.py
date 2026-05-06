import os
import sys
import fitz  # PyMuPDF
from docx import Document

# When running as a PyInstaller EXE, __file__ points to the temp extraction dir.
# sys.executable points to the actual EXE, so dirname gives the folder it lives in.
if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)


def pdf_to_markdown(pdf_path):
    doc = fitz.open(pdf_path)
    md = []

    for page in doc:
        blocks = page.get_text("blocks")

        for b in blocks:
            text = b[4].strip()
            if not text:
                continue

            if text.isupper():
                md.append(f"# {text}")
            elif len(text) < 80:
                md.append(f"## {text}")
            else:
                md.append(text)

        md.append("\n---\n")

    return "\n\n".join(md)


def docx_to_markdown(docx_path):
    doc = Document(docx_path)
    md = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        style = para.style.name
        if style.startswith("Heading 1"):
            md.append(f"# {text}")
        elif style.startswith("Heading 2"):
            md.append(f"## {text}")
        elif style.startswith("Heading 3"):
            md.append(f"### {text}")
        elif style.startswith("Heading 4"):
            md.append(f"#### {text}")
        elif style.startswith("Heading 5"):
            md.append(f"##### {text}")
        elif style.startswith("Heading 6"):
            md.append(f"###### {text}")
        elif style.startswith("List"):
            md.append(f"- {text}")
        else:
            md.append(text)

    return "\n\n".join(md)


def main():
    for filename in os.listdir(BASE_DIR):
        lower = filename.lower()

        if lower.endswith(".pdf"):
            src_path = os.path.join(BASE_DIR, filename)
            md_path = os.path.join(OUTPUT_DIR, filename[:-4] + ".md")
            print(f"Processing PDF: {filename}")
            try:
                md_text = pdf_to_markdown(src_path)
                with open(md_path, "w", encoding="utf-8") as f:
                    f.write(md_text)
            except Exception as e:
                print(f"Error with {filename}: {e}")

        elif lower.endswith(".docx"):
            src_path = os.path.join(BASE_DIR, filename)
            md_path = os.path.join(OUTPUT_DIR, filename[:-5] + ".md")
            print(f"Processing Word: {filename}")
            try:
                md_text = docx_to_markdown(src_path)
                with open(md_path, "w", encoding="utf-8") as f:
                    f.write(md_text)
            except Exception as e:
                print(f"Error with {filename}: {e}")


if __name__ == "__main__":
    main()
    input("\nDone. Press Enter to exit...")
