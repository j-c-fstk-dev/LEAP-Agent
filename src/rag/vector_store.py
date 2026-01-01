import math

# Banco de dados em memória pura (sem bibliotecas pesadas)
_memory_db = {
    "documents": [],
    "embeddings": [],
    "metadatas": [],
    "ids": []
}

def dot_product(v1, v2):
    return sum(x * y for x, y in zip(v1, v2))

def upsert_chunks(chunks, embeddings, ids, metadatas):
    global _memory_db
    _memory_db["documents"].extend(chunks)
    _memory_db["embeddings"].extend(embeddings)
    _memory_db["ids"].extend(ids)
    _memory_db["metadatas"].extend(metadatas)
    print(f"Armazenado: {len(chunks)} chunks.")

def query_chunks(query_embedding, n_results=5):
    global _memory_db
    if not _memory_db["embeddings"]:
        return {"documents": [[]]}

    # Similaridade usando Python puro
    scores = []
    for i, emb in enumerate(_memory_db["embeddings"]):
        score = dot_product(emb, query_embedding)
        scores.append((score, i))
    
    # Ordena pelos melhores scores
    scores.sort(key=lambda x: x[0], reverse=True)
    top_indices = [idx for score, idx in scores[:n_results]]
    
    results = [_memory_db["documents"][i] for i in top_indices]
    return {"documents": [results]}