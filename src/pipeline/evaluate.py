import json
import re
from ..rag.embedder import get_embedder
from ..rag.vector_store import query_chunks
from ..config import TOP_K, TEMPERATURE_ANALYSIS
from ..llm.gemini_client import generate_text
from ..llm.prompts import EVALUATE_SYSTEM, EVALUATE_USER

def run_evaluate(sector: str, geography: str):
    """
    Executa a avaliação LEAP: recupera documentos e processa via LLM.
    """
    embedder = get_embedder()

    # 1. Busca semântica no banco vetorial
    query = f"nature dependencies impacts {sector} {geography}"
    q_emb = embedder.encode(
        [query],
        normalize_embeddings=True
    )[0].tolist()

    retrieved = query_chunks(q_emb, TOP_K)
    
    # Valida se há documentos recuperados
    if not retrieved or not retrieved["documents"][0]:
        excerpts = "No specific documents found in database. Using general knowledge."
    else:
        excerpts = "\n".join(retrieved["documents"][0])

    # 2. Formata o prompt
    prompt = EVALUATE_USER.format(
        sector=sector,
        geography=geography,
        excerpts=excerpts
    )

    # 3. Chama o LLM
    raw_text = generate_text(
        system_prompt=EVALUATE_SYSTEM,
        user_prompt=prompt,
        temperature=TEMPERATURE_ANALYSIS
    )

    # 4. Parser Robusto de JSON
    try:
        # Tenta encontrar o bloco JSON caso a IA mande texto extra ou markdown
        json_match = re.search(r"(\{.*\})", raw_text, re.DOTALL)
        if json_match:
            clean_json = json_match.group(1)
            return json.loads(clean_json)
        else:
            # Tenta carregar o texto bruto se não houver lixo em volta
            return json.loads(raw_text)
            
    except Exception as e:
        # Em caso de falha, retorna um objeto válido para a UI não quebrar
        print(f"DEBUG - Erro no Parse: {str(e)}")
        print(f"DEBUG - Texto Bruto: {raw_text}")
        return {
            "items": [],
            "summary": f"Erro ao processar análise. A IA não retornou um formato válido. Verifique os logs."
        }