import streamlit as st

st.set_page_config(page_title="AI Customer Support Chatbot", layout="centered")
st.title("AI Customer Support Chatbot (Demo)")
st.markdown("This is a demo Streamlit frontend for a RAG-based chatbot.\n\nReplace the placeholder with your LangChain/OpenAI logic.")

uploaded = st.file_uploader("Upload reference documents (PDF / TXT)", accept_multiple_files=True)
if uploaded:
    st.write(f"Uploaded {len(uploaded)} file(s). In a real app we'd index them and enable RAG queries.")

user_input = st.text_input("Ask a question about the documents or company:")
if st.button("Get Answer"):
    if not user_input:
        st.warning("Please enter a question.")
    else:
        # Placeholder response - replace with model call and retrieval
        st.info("**Demo answer (replace with RAG response):**")
        st.write("This is a placeholder answer. Integrate LangChain + embeddings + OpenAI to return real answers.")
