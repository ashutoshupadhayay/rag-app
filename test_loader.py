from rag.loaders import load_pdfs


documents = load_pdfs()

print("Total documents:", len(documents))

print("\nFirst document:")
print(documents[0])

print("\nExtracted text:")
print(documents[0].page_content)

print("\nMetadata:")
print(documents[0].metadata)