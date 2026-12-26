from langchain_core.prompts import ChatPromptTemplate

from rag.retrievers import get_similarity_retriever
from rag.llm import get_llm


def ask_question(question: str):

    # Step 1: Get retriever
    retriever = get_similarity_retriever(k=3)

    # Step 2: Retrieve relevant documents
    documents = retriever.invoke(question)

    # Step 3: Convert documents into context
    context = "\n\n".join(
        document.page_content for document in documents
    )

    # Step 4: Create prompt
    prompt = ChatPromptTemplate.from_template("""
    You are an HR policy assistant.

    Answer the question using only the provided context.
    If the answer is not available in the context,
    say that you don't have enough information.

    Context:
    {context}

    Question:
    {question}
    """)

    # Step 5: Prepare prompt input
    formatted_prompt = prompt.invoke({
        "context": context,
        "question": question
    })

    print("Formatted Prompt:")
    print(formatted_prompt)

    # Step 6: Get LLM
    llm = get_llm()

    # Step 7: Generate answer
    response = llm.invoke(formatted_prompt)

    return {
        "answer": response.content,
        "source_documents": documents
    }