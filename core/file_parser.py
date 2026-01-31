import pdfplumber
from docx import Document

def extract_text(file, file_type):
    text=""

    if file_type=="pdf":
        with pdfplumber.open(file) as pdf:
            for p in pdf.pages:
                if p.extract_text():
                    text+=p.extract_text()+"\n"

    elif file_type=="docx":
        doc=Document(file)
        for para in doc.paragraphs:
            text+=para.text+"\n"

    else:
        text=file.read().decode("utf-8")

    return text
