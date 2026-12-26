
import streamlit as st
from rag.chain import ask_question


# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="HR RAG Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 HR RAG Assistant")
st.caption("Ask questions about your HR policies using Retrieval-Augmented Generation.")

# -----------------------------
# Initialize chat history
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("RAG Assistant")
    st.write("Ask questions based on your ingested PDF documents.")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("How it works")
    st.write("1. Enter your question.")
    st.write("2. ChromaDB retrieves relevant chunks.")
    st.write("3. Groq generates an answer.")
    st.write("4. Sources are displayed below the answer.")


# -----------------------------
# Display previous messages
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        # Display sources for assistant messages
        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("📄 View source documents"):
                for index, source in enumerate(message["sources"], start=1):
                    st.markdown(f"**Source {index}: {source['filename']}**")
                    st.caption(f"Page: {source['page']}")
                    st.write(source["content"])
                    st.divider()


# -----------------------------
# User input
# -----------------------------
question = st.chat_input("Ask something about your PDF...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Get answer from RAG chain
    with st.chat_message("assistant"):

        with st.spinner("Searching documents and generating answer..."):

            try:
                result = ask_question(question)

                answer = result["answer"]
                source_documents = result["source_documents"]

                # Prepare source information for the UI
                sources = []

                for document in source_documents:
                    metadata = document.metadata

                    sources.append({
                        "filename": metadata.get("source", "Unknown"),
                        "page": metadata.get("page", 0) + 1,
                        "content": document.page_content
                    })

                # Display answer
                st.markdown(answer)

                # Display source documents
                if sources:
                    with st.expander("📄 View source documents"):
                        for index, source in enumerate(sources, start=1):
                            st.markdown(
                                f"**Source {index}: {source['filename']}**"
                            )
                            st.caption(f"Page: {source['page']}")
                            st.write(source["content"])
                            st.divider()

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
