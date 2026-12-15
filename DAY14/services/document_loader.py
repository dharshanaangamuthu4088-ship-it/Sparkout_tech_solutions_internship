from pathlib import Path
from pypdf import PdfReader

DOCUMENTS_FOLDER = Path(__file__).resolve().parent.parent / "documents"

def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def load_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text

def load_documents():

    documents = []

    for file_path in DOCUMENTS_FOLDER.iterdir():

        if file_path.suffix == ".txt":
            content = load_txt(file_path)

        elif file_path.suffix == ".md":
            content = load_txt(file_path)

        elif file_path.suffix == ".pdf":
            content = load_pdf(file_path)

        else:
            continue

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents