import os
from typing import List, Dict, Union
from PyPDF2 import PdfReader
from docx import Document


#  Function to extract text from a PDF file
def read_pdf_file(file_path: str) -> str:
    text = ""
    with open(file_path, "rb") as f:
        pdf = PdfReader(f)
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


#  Function to read plain text (.txt) files
def read_txt_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


#  Function to extract text from DOCX (Word) files
def read_docx_file(file_path: str) -> str:
    doc = Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs])


#  Main loader function that determines file type and loads content
def load_documents(file) -> List[Dict]:
    """
    Loads a single file (PDF, TXT, DOCX) and returns a list of document dictionaries.
    Each dict contains: filename, filetype, and text content.
    """
    # Check if file is a Gradio NamedString or normal file path
    file_path = file.name if hasattr(file, "name") else file
    filename = os.path.basename(file_path)
    ext = filename.split(".")[-1].lower()  # Get file extension (e.g. pdf, txt)

    try:
        # Use the correct function based on file extension
        if ext == "pdf":
            content = read_pdf_file(file_path)
        elif ext == "txt":
            content = read_txt_file(file_path)
        elif ext == "docx":
            content = read_docx_file(file_path)
        else:
            raise ValueError(f"Unsupported file type: {ext}")

        # Return a document structure used across the pipeline
        return [
            {
                "filename": filename,
                "filetype": ext,
                "content": content.strip(),  # Remove leading/trailing spaces
            }
        ]

    except Exception as e:
        # Handle and log error if file loading fails
        print(f"[ERROR] Failed to load document: {e}")
        return []
