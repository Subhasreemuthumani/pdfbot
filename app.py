import streamlit as st
from utils.helper import save_uploaded_file, cleanup_file
from utils.llm import chunk_pdf_text, create_retriever, create_retrieval_qa_chain

st.set_page_config(page_title="PDF Q&A Bot 💬", layout="wide")

st.title("📄 Ask Questions About Your PDF")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file:
    with st.spinner("Processing PDF..."):
        file_path = save_uploaded_file(uploaded_file)
        chunks = chunk_pdf_text(file_path)
        retriever = create_retriever(chunks)
        qa_chain = create_retrieval_qa_chain(retriever)
        st.success("PDF ready! Ask your questions below 👇")

    user_question = st.text_input("Ask a question:")

    if user_question:
        with st.spinner("Thinking..."):
            response = qa_chain(user_question)
            st.subheader("Answer:")
            st.write(response['result'])

            with st.expander("Show Source Documents"):
                for i, doc in enumerate(response["source_documents"]):
                    st.markdown(f"*Source {i+1}:* {doc.metadata.get('source', 'N/A')}")
                    st.write(doc.page_content)

    # Clean up file
    cleanup_file(file_path)