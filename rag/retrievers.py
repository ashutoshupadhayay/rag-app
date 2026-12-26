
from rag.vector_store import get_vector_store


def get_similarity_retriever(k=3):
    vector_store = get_vector_store()

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": k
        }
    )

    return retriever
