def chunk_text(text, chunk_size=1000, overlap=200):
    """
    Divide o texto em pedaços menores para processamento do LLM.
    """
    if not text:
        return []
    
    chunks = []
    step = chunk_size - overlap
    
    for i in range(0, len(text), step):
        chunks.append(text[i:i + chunk_size])
        
    return chunks