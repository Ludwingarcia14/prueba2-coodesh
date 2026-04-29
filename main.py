from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import re
from collections import Counter
from typing import Dict, Any
from textblob import TextBlob

# Inicialización de la aplicación FastAPI
app = FastAPI(
    title="Text Analysis API - Coodesh Challenge",
    description="API para analizar texto y detectar sentimiento.",
    version="1.0.0"
)
@app.get("/", tags=["Inicio"])
def read_root():
    return {
        "mensaje": "Bienvenidos al text analysis api",
        "documentación": "Vista /docs para probar el endpoint"
    }

# Modelo de datos de entrada
class TextRequest(BaseModel):
    text: str

# Almacenamiento en memoria para el endpoint opcional (Caché)
last_analysis_cache = {
    "words": set()
}

# Lista básica de stopwords
STOPWORDS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "y", "o", "pero", 
    "si", "de", "en", "a", "para", "con", "por", "su", "sus", "te", "se", 
    "lo", "es", "del", "al", "que", "como", "más", "me", "mi", "esto", 
    "este", "esta", "eso", "esa", "the", "a", "an", "and", "or", "but", 
    "if", "of", "in", "to", "for", "with", "by", "on", "it", "is", "that"
}

def get_sentiment(text: str) -> str:
    """
    Realiza el analisis de sentimiento de forma local usando TextBlob.
    """ 
    try:
        analysis = TextBlob(text)
        sentiment = analysis.sentiment  # type: ignore[attr-defined]
        polarity = getattr(sentiment, "polarity", 0)
        if polarity > 0:
            return "positivo"
        elif polarity == 0:
            return "neutral"
        elif polarity < 0:
            return "negativo"
        else:
            return "neutral"
    except Exception:
        return "error al analizar sentimiento"

@app.post("/analyze-text", status_code=200)
def analyze_text(payload: TextRequest) -> Dict[str, Any]:
    text = payload.text
    if not text.strip():
        raise HTTPException(status_code=400, detail="El texto no puede estar vacío.")

    # 1. Recuento total de palabras
    words = re.findall(r'\b\w+\b', text.lower())
    total_words = len(words)

    # 2. Las 5 palabras más frecuentes
    filtered_words = [w for w in words if w not in STOPWORDS]
    top_5_words = dict(Counter(filtered_words).most_common(5))

    # 3. Resumen de sentimiento
    sentiment = get_sentiment(text)

    # Guardar en caché para el endpoint opcional GET /search-term
    last_analysis_cache["words"] = set(words)

    return {
        "total_words": total_words,
        "top_5_words": top_5_words,
        "sentiment": sentiment
    }

@app.get("/search-term", status_code=200)
def search_term(term: str = Query(..., description="Término a buscar en el último análisis")):
    term_lower = term.lower()
    found = term_lower in last_analysis_cache["words"]
    
    return {
        "term": term,
        "found_in_last_analysis": found
    }
