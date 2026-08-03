"""Read text from PDF and DOCX documents."""
import fitz  # PyMuPDF
from docx import Document


def read_pdf(filepath):
    """Extract all text from a PDF using PyMuPDF."""
    text = ""
    doc = fitz.open(filepath)
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


def read_docx(filepath):
    doc = Document(filepath)
    paragraphs = [p.text for p in doc.paragraphs]
    return "\n".join(paragraphs)


def read_document(filepath):
    
    if filepath.lower().endswith(".pdf"):
        return read_pdf(filepath)
    elif filepath.lower().endswith(".docx"):
        return read_docx(filepath)
    else:
        raise ValueError(f"Unsupported file type: {filepath}")


# Quick test when run directly
if __name__ == "__main__":
    print("--- PDF TEST ---")
    print(read_document("data/techpack_01.pdf")[:300])
    print("\n--- DOCX TEST ---")
    print(read_document("data/techpack_02.docx")[:300])