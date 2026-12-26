import hashlib

from rag.config import PDF_DIR, COLLECTION_NAME
from rag.loaders import load_pdfs
from rag.splitter import split_documents
from rag.vector_store import get_vector_store


def calculate_file_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()


def ingest_pdfs():

    vector_store = get_vector_store()

    existing_data = vector_store.get()

    existing_hashes = {}

    for metadata in existing_data["metadatas"]:
        if metadata:
            existing_hashes[metadata["source"]] = metadata.get("file_hash")

    pdf_files = list(PDF_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found.")
        return 0

    total_ingested = 0

    for pdf_file in pdf_files:

        current_hash = calculate_file_hash(pdf_file)
        existing_hash = existing_hashes.get(pdf_file.name)

        # Skip unchanged PDF
        if current_hash == existing_hash:
            print(f"Skipping unchanged PDF: {pdf_file.name}")
            continue

        # Remove old chunks if PDF was updated
        if existing_hash is not None:
            print(f"Updating PDF: {pdf_file.name}")

            vector_store.delete(
                where={"source": pdf_file.name}
            )
        else:
            print(f"New PDF found: {pdf_file.name}")

        # Load and split this PDF
        from langchain_community.document_loaders import PyPDFLoader

        loader = PyPDFLoader(str(pdf_file))
        documents = loader.load()

        for doc in documents:
            doc.metadata["source"] = pdf_file.name
            doc.metadata["file_hash"] = current_hash

        chunks = split_documents(documents)

        ids = [
            f"{pdf_file.stem}-{i}"
            for i in range(len(chunks))
        ]

        vector_store.add_documents(
            documents=chunks,
            ids=ids
        )

        print(f"Stored {len(chunks)} chunks from {pdf_file.name}")

        total_ingested += len(chunks)

    print(f"\nTotal new/updated chunks: {total_ingested}")

    return total_ingested

if __name__ == "__main__":
    ingest_pdfs()    