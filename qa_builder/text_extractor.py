import PyPDF2
import docx
import tempfile
import os
from typing import Union
from io import BytesIO

def extract_text(file: Union[BytesIO, tempfile._TemporaryFileWrapper], file_type: str) -> str:
    """
    Extracts text from PDF or DOCX file.

    Args:
        file: Uploaded file-like object from Streamlit.
        file_type (str): Either "pdf" or "docx".

    Returns:
        str: Extracted plain text.
    """
    
    if file_type == "pdf":
        return extract_text_from_pdf(file)
    elif file_type == "docx":
        return extract_text_from_docx(file)
    else:
        raise ValueError("Unsupported file type. Must be 'pdf' or 'docx'.")

def extract_text_from_pdf(file: Union[BytesIO, tempfile._TemporaryFileWrapper]) -> str:
    """
    Extracts text from a PDF file using PyMuPDF.
    """
    reader = PyPDF2.PdfReader(file)
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text()
    return pdf_text.strip()

def extract_text_from_docx(file: Union[BytesIO, tempfile._TemporaryFileWrapper]) -> str:
    """
    Extracts text from a DOCX file using python-docx.
    """
    text = ""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
        tmp.write(file.read())
        tmp_path = tmp.name

    try:
        doc = docx.Document(tmp_path)
        text = "\n".join([para.text for para in doc.paragraphs])
    finally:
        os.remove(tmp_path)  # Clean up temp file

    return text.strip()
