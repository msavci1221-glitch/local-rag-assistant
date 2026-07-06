import streamlit as st
from retrieval import search

st.set_page_config(
    page_title="Local RAG",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Local RAG Assistant")

st.write(
    """
Bu uygulama Microsoft Foundry Local kullanarak
tamamen lokal çalışan bir RAG sistemidir.
"""
)

question = st.text_input(
    "Sorunuzu yazın"
)

if st.button("Sor"):

    if question.strip() == "":
        st.warning("Lütfen bir soru giriniz.")

    else:

        with st.spinner("Cevap oluşturuluyor..."):

            answer = search(question)

        st.success("Cevap hazır.")

        st.subheader("Cevap")

        st.write(answer)