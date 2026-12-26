from langchain_chroma import Chroma
from rag.config import CHROMA_DIR, COLLECTION_NAME
from rag.embeddings import get_embeddings


def get_vector_store():
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store