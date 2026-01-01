from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import uuid
import pandas as pd

from src.config import UPLOAD_DIR
from src.utils.io import save_upload
from src.rag.pdf_loader import extract_pdf_text
from src.rag.chunker import chunk_text
from src.rag.embedder import embed_texts
from src.rag.vector_store import upsert_chunks
from src.pipeline.evaluate import run_evaluate
from src.pipeline.strategy_report import generate_strategy

st.set_page_config(page_title="NaturaLogic LEAP Copilot", layout="wide")
st.title("NaturaLogic LEAP Copilot (MVP)")

sector = st.selectbox("Sector", ["Agriculture", "Food", "Mining", "Energy"])
geography = st.text_input("Geography", "Brazil")

uploaded = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded and st.button("Index document"):
    path = save_upload(uploaded, UPLOAD_DIR, uploaded.name)
    text, _ = extract_pdf_text(path)
    chunks = chunk_text(text)
    embeddings = embed_texts(chunks)
    doc_id = str(uuid.uuid4())
    upsert_chunks(doc_id, chunks, embeddings)
    st.success("Document indexed.")

if st.button("Run LEAP Evaluate"):
    result = run_evaluate(sector, geography)
    df = pd.DataFrame(result["items"])
    st.dataframe(df)
    st.write(result["summary"])

    if st.button("Generate Strategy"):
        strategy = generate_strategy(sector, geography, result)
        st.text_area("TNFD Strategy Draft", strategy, height=300)
