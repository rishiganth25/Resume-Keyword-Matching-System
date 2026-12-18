
import fitz
from docx import Document
from io import BytesIO


def extract_pdf_text(file_bytes):

    text = ""

    pdf = fitz.open(
        stream=file_bytes,
        filetype="pdf"
    )

    for page in pdf:
        text += page.get_text("text") + "\n"

    pdf.close()

    return text.strip()


def extract_docx_text(file_bytes):

    document = Document(BytesIO(file_bytes))

    text = []

    for paragraph in document.paragraphs:
        text.append(paragraph.text)

    return "\n".join(text).strip()


def extract_resume_text(file_bytes, file_type):

    if file_type == "pdf":

        return extract_pdf_text(file_bytes)

    elif file_type == "docx":

        return extract_docx_text(file_bytes)

    else:

        raise ValueError("Unsupported file format")
