import os
import uuid
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do .env
load_dotenv()

from src.config import UPLOAD_DIR
from src.utils.io import save_upload
from src.rag.pdf_loader import extract_pdf_text
from src.rag.chunker import chunk_text
from src.rag.embedder import embed_texts
from src.rag.vector_store import upsert_chunks
from src.pipeline.evaluate import run_evaluate
from src.pipeline.strategy_report import generate_strategy

# Configuração da Página (Sintaxe 2026)
st.set_page_config(page_title="NaturaLogic LEAP Copilot", layout="wide")
st.title("NaturaLogic LEAP Copilot (MVP)")

# --- ESTADO DA SESSÃO ---
# Mantém os dados vivos entre cliques de botões
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

# --- SIDEBAR / INPUTS ---
sector = st.selectbox("Sector", ["Agriculture", "Food", "Mining", "Energy"])
geography = st.text_input("Geography", "Brazil")

uploaded = st.file_uploader("Upload PDF", type=["pdf"])

# --- 1. INDEXAÇÃO ---
if uploaded and st.button("Index document"):
    with st.spinner("Processing PDF and creating embeddings..."):
        # Salva e extrai texto
        path = save_upload(uploaded, UPLOAD_DIR, uploaded.name)
        text, _ = extract_pdf_text(path)
        
        # Processamento RAG
        chunks = chunk_text(text)
        embeddings = embed_texts(chunks)
        
        # Preparação para o Vector Store (Corrigindo os 4 argumentos)
        ids = [str(uuid.uuid4()) for _ in chunks]
        metadatas = [{"source": uploaded.name, "page": i} for i, _ in enumerate(chunks)]
        
        # Upsert corrigido
        upsert_chunks(chunks, embeddings, ids, metadatas)
        st.success(f"Successfully indexed {len(chunks)} chunks from {uploaded.name}")

st.divider()

# --- 2. AVALIAÇÃO LEAP ---
if st.button("Run LEAP Evaluate"):
    with st.spinner("Gemini is analyzing your data..."):
        # Salva no estado da sessão para não perder ao clicar no próximo botão
        st.session_state.analysis_result = run_evaluate(sector, geography)

# Exibe resultados se existirem
if st.session_state.analysis_result:
    result = st.session_state.analysis_result
    
    st.subheader("Nature-related Risks & Impacts (LEAP)")
    
    if "items" in result and result["items"]:
        df = pd.DataFrame(result["items"])
        # Atualizado para padrão 2026: width='stretch'
        st.dataframe(df, width='stretch')
    
    st.write("### Executive Summary")
    st.info(result.get("summary", "No summary available."))

    st.divider()

    # --- 3. RELATÓRIO DE ESTRATÉGIA ---
    if st.button("Generate TNFD Strategy Draft"):
        with st.spinner("Drafting strategy report..."):
            strategy_text = generate_strategy(sector, geography, result)
            st.subheader("Final Strategy Draft")
            st.text_area("Generated Content", strategy_text, height=450)
            
            # Botão de download para facilitar o Pitch
            st.download_button(
                label="Download Report as TXT",
                data=strategy_text,
                file_name=f"TNFD_Strategy_{sector}.txt",
                mime="text/plain"
            )