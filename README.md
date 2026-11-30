# Estimador de Proyectos de Software (Arquitectura CAG)

Servicio backend desarrollado con **FastAPI** que utiliza **Cache-Augmented Generation (CAG)** para generar estimaciones técnicas a partir de transcripciones de reuniones, tomando como referencia estimaciones históricas inyectadas en el contexto del sistema.

## Requisitos previos
- Python 3.11+
- [uv](https://astral.sh) instalado

## Configuración

1. Clona el repositorio y entra en la carpeta del proyecto.
2. Instala las dependencias:
   ```bash
   uv sync
   ```
3. Crea tu archivo `.env` a partir de la plantilla:
   ```bash
   cp .env.example .env
   ```
4. Añade tu API Key de OpenAI o Anthropic en `.env`.

## Ejecución y pruebas

Arranca el servidor de desarrollo:
```bash
uv run uvicorn app.main:app --reload
```

Prueba el endpoint usando la transcripción de ejemplo incluida en el repositorio:
```bash
curl -X POST http://localhost:8000/api/v1/estimate \
  -H "Content-Type: application/json" \
  -d "{\"transcription\": \"\$(cat data/sample_transcription.txt)\"}"
```

Documentación interactiva disponible en: `http://localhost:8000/docs`
