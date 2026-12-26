from rag.retrievers import get_similarity_retriever

retriever = get_similarity_retriever(k=3)

docs = retriever.invoke("What is the official name of the company mentioned in the HR Policy Handbook?")

for i, doc in enumerate(docs, start=1):
    print(f"\nRESULT {i}")
    print("PAGE:", doc.metadata.get("page_label"))
    print("CONTENT:", doc.page_content)
    print("-" * 50)