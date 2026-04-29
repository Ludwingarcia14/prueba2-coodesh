# Text Analysis API

API REST para análisis de textos, detección de sentimientos y análisis de frecuencia de palabras.

## Descripción

API desarrollada con FastAPI que proporciona:
- Conteo de palabras
- Palabras más frecuentes (top 5)
- Análisis de sentimiento
- Búsqueda de términos en análisis anteriores

## Requisitos

- Python 3.8+
- pip

## Instalación

```bash
git clone <repositorio>
cd prueba2-coodesh
python -m venv .venv
```

Activar ambiente virtual:

Windows (CMD):
```cmd
.venv\Scripts\activate.bat
```

Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn main:app --reload
```

La API estará disponible en `http://localhost:8000`

Documentación interactiva: `http://localhost:8000/docs`

## Endpoints

### GET `/`
Mensaje de bienvenida.

### POST `/analyze-text`
Analiza un texto.

**Entrada:**
```json
{
  "text": "Tu texto aquí"
}
```

**Salida:**
```json
{
  "total_words": 3,
  "top_5_words": {"texto": 1, "tu": 1},
  "sentiment": "neutral"
}
```

### GET `/search-term`
Busca un término en el último análisis.

**Parámetro:** `term=palabra`

**Salida:**
```json
{
  "term": "palabra",
  "found_in_last_analysis": true
}
```

## Solución de problemas

**Puerto 8000 ocupado:**
```bash
uvicorn main:app --port 8001 --reload
```

**Dependencias con error:**
```bash
pip install --upgrade -r requirements.txt
```

**TextBlob necesita datos:**
```bash
python -m textblob.download_corpora
```