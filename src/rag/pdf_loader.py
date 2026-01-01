from pypdf import PdfReader

def extract_pdf_text(pdf_path):
    """
    Extrai o texto do PDF usando pypdf (Python puro).
    Retorna uma tupla (texto, metadados).
    """
    text = ""
    metadata = {}
    try:
        reader = PdfReader(pdf_path)
        # Extrai metadados básicos
        metadata = {
            "author": reader.metadata.get('/Author', 'Unknown'),
            "pages": len(reader.pages)
        }
        
        # Extrai texto de cada página
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
                
        return text, metadata
    except Exception as e:
        print(f"Erro ao processar PDF: {e}")
        return f"Erro na extração: {str(e)}", {}