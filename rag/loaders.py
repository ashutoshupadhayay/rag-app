from langchain_community.document_loaders import PyPDFLoader

from rag.config import PDF_DIR


def load_pdfs():

    documents = []

    pdf_files = list(PDF_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in {PDF_DIR}"
        )

    for pdf_file in pdf_files:

        loader = PyPDFLoader(str(pdf_file))

        pages = loader.load()

        for page in pages:
            page.metadata["source"] = pdf_file.name

        documents.extend(pages)

    return documents