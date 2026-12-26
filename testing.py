# from rag.loaders import load_pdfs
# from rag.splitter import split_documents


# # Step 1: Load original PDF documents
# documents = load_pdfs()

# print("Original documents:", len(documents))


# # Step 2: Split documents
# chunks = split_documents(documents)

# print("Total chunks:", len(chunks))


# # Step 3: Inspect first chunk
# print("\nFIRST CHUNK")
# print(chunks[0].page_content)

# print("\nFIRST CHUNK METADATA")
# print(chunks[0].metadata)


# # Step 4: Inspect every chunk
# for index, chunk in enumerate(chunks):

#     print(f"\nChunk {index + 1}")

#     print("Characters:", len(chunk.page_content))

#     print("Source:", chunk.metadata.get("source"))

#     print("Page:", chunk.metadata.get("page"))


# from rag.loaders import load_pdfs
# from rag.splitter import split_documents
# from rag.embeddings import get_embeddings


# # Step 1: Load PDF pages
# documents = load_pdfs()

# # Step 2: Split pages into chunks
# chunks = split_documents(documents)

# print("Total chunks:", len(chunks))


# # Step 3: Load embedding model
# embeddings = get_embeddings()

# # Step 4: Convert all chunks into vectors
# texts = [chunk.page_content for chunk in chunks]
# vectors = embeddings.embed_documents(texts)


# # Step 5: Inspect the results
# print("\nTotal vectors:", len(vectors))
# print("First vector dimensions:", len(vectors[0]))
# print("First 10 vector values:", vectors[0][:10])


# # Step 6: Convert a user question into a vector
# question = "When does the office start?"

# query_vector = embeddings.embed_query(question)

# print("\nQuery:", question)
# print("Query vector dimensions:", len(query_vector))
# print("First 10 query vector values:", query_vector[:10])


# from rag.loaders import load_pdfs
# from rag.splitter import split_documents
# from rag.vector_store import get_vector_store


# # Step 1: Load PDF pages
# documents = load_pdfs()

# # Step 2: Split pages into chunks
# chunks = split_documents(documents)

# print("Total chunks:", len(chunks))


# # Step 3: Connect to ChromaDB
# vector_store = get_vector_store()


# # Step 4: Create IDs for the chunks
# ids = [f"hr-policy-chunk-{i}" for i in range(len(chunks))]


# # Step 5: Store chunks and their embeddings
# vector_store.add_documents(
#     documents=chunks,
#     ids=ids
# )

# print("\nDocuments successfully stored!")


# Step 6: Check how many records are stored
# stored_data = vector_store.get()

# print("Total records in ChromaDB:", len(stored_data["ids"]))


# # Step 7: Search using a question
# question = "When does the office start?"

# results = vector_store.similarity_search(
#     question,
#     k=1
# )

# print("\nSEARCH RESULTS")

# for index, result in enumerate(results):
#     print(f"\nResult {index + 1}")
#     print("Text:", result.page_content)
#     print("Metadata:", result.metadata)



# from rag.retrievers import get_similarity_retriever


# # Step 1: Create retriever
# retriever = get_similarity_retriever(k=3)


# # Step 2: Ask a question
# question = "When does the office start?"


# # Step 3: Retrieve relevant chunks
# results = retriever.invoke(question)


# # Step 4: Display results
# print("Question:", question)
# print("Number of results:", len(results))

# for index, doc in enumerate(results):
#     print(f"\nResult {index + 1}")
#     print("Content:", doc.page_content)
#     print("Source:", doc.metadata.get("source"))
#     print("Page:", doc.metadata.get("page"))


# from rag.llm import get_llm

# llm = get_llm()

# response = llm.invoke(
#     "Explain what Retrieval-Augmented Generation is in simple words."
# )

# print("LLM Response:")
# print(response.content)

# from rag.chain import ask_question

# question = "What is the company's annual revenue?"

# result = ask_question(question)

# print("\nQUESTION:")
# print(question)

# print("\nANSWER:")
# print(result["answer"])

# print("\nSOURCE DOCUMENTS:")

# for index, doc in enumerate(result["source_documents"], start=1):
#     print(f"\nSource {index}")
#     print("File:", doc.metadata.get("source"))
#     print("Page:", doc.metadata.get("page"))
#     print("Content:", doc.page_content)


# from rag.vector_store import get_vector_store

# vector_store = get_vector_store()
# vector_store.delete_collection()

# print("Old collection deleted.")

from rag.vector_store import get_vector_store

vector_store = get_vector_store()

results = vector_store.get(
    include=["documents", "metadatas"]
)

print("Total stored records:", len(results["documents"]))

for i, content in enumerate(results["documents"]):
    if "NORTHSTAR CLOUD SYSTEMS" in content.upper():
        print("\nCompany name found!")
        print("Page:", results["metadatas"][i].get("page_label"))
        print("Content:", content)