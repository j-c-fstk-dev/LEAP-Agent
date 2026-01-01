import json
from ..llm.gemini_client import generate_text
from ..llm.prompts import STRATEGY_SYSTEM, STRATEGY_USER
from ..config import TEMPERATURE_WRITING

def generate_strategy(sector, geography, evaluate_json):
    # Garantir que evaluate_json seja uma string curta o suficiente
    # Se vier como dicionário, converte para string
    if isinstance(evaluate_json, dict):
        items_str = json.dumps(evaluate_json.get("items", []), indent=2)
    else:
        items_str = str(evaluate_json)

    # Limita o tamanho para não estourar o buffer do terminal/hardware
    items_str = items_str[:4000] 

    prompt = STRATEGY_USER.format(
        sector=sector, 
        geography=geography, 
        items_json=items_str
    )

    text = generate_text(
        system_prompt=STRATEGY_SYSTEM,
        user_prompt=prompt,
        temperature=TEMPERATURE_WRITING
    )

    return text