from app import summarize_from_input
import streamlit as st

st.title("📄 PDF + Text Summarizer")

text_input = st.text_area("Enter text (optional)")
pdf_file = st.file_uploader("Upload PDF", type=["pdf"])
question = st.text_input("Ask a question")

if st.button("Submit"):
    pdf_path = None

    try:
        if pdf_file:
            with open("temp.pdf", "wb") as f:
                f.write(pdf_file.read())
            pdf_path = "temp.pdf"

        if text_input or pdf_path:
            with st.spinner("Summarizing..."):
                answer = summarize_from_input(
                    text=text_input,
                    pdf_path=pdf_path,
                    question=question
    
                )

            st.subheader("Answer")
            st.write(answer)
        else:
            st.warning("Please provide either text input or a PDF file.")

    except Exception as e:
        st.error("❌ Backend error")
        st.exception(e)
