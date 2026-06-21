import PyPDF2
from docx import Document
import io

def extract_text(file_bytes, filename):
    text = ""
    if filename.endswith('.pdf'):
        reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
        for page in reader.pages:
            text += page.extract_text() or ""
    elif filename.endswith('.docx'):
        doc = Document(io.BytesIO(file_bytes))
        for para in doc.paragraphs:
            text += para.text + "\n"
    else:
        text = file_bytes.decode('utf-8', errors='ignore')
    return text