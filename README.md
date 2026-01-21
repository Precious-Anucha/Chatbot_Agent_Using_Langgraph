# Chatbot Agent (LangGraph + Azure OpenAI)

Modular LangGraph chatbot that uses Azure OpenAI and a Wikipedia tool. The code is structured for clarity and reuse across configuration, tooling, graph construction, and service layers.

## Project layout
- `app/config.py` — Azure OpenAI config loader (env-driven, no hard-coded secrets)
- `app/tools.py` — external tools (Wikipedia)
- `app/graph.py` — LangGraph wiring (state, nodes, memory, tool routing)
- `app/service.py` — reusable interface to stream or fetch final answers
- `app/main.py` — simple CLI-style entrypoint demonstrating usage
- `requirements.txt` — Python dependencies

## Prerequisites
- Python 3.10+ recommended
- An Azure OpenAI deployment and API key

## Setup
```bash
python -m venv .venv
.\.venv\Scripts\activate  # Windows PowerShell
pip install -r requirements.txt
```

## Configuration (environment variables)
- `AZURE_OPENAI_API_KEY` **(required)**
- `AZURE_OPENAI_DEPLOYMENT` (default: `gpt-4o`)
- `AZURE_OPENAI_ENDPOINT` (default: `https://job-recommender-system.openai.azure.com/`)
- `AZURE_OPENAI_API_VERSION` (default: `2024-12-01-preview`)
- `AZURE_OPENAI_TEMPERATURE` (default: `0`)

Set them in your shell or a `.env` file (if you use one) before running.

## Running
From the project root:
```bash
python -m app.main
```
This runs the sample questions in `app/main.py`. For your own prompt:
```bash
python -m app.main "Your question here"
```
(You can adapt `main.py` to accept CLI args if desired.)

## Using the service in code
```python
from app.service import get_answer, stream_answer

final_messages = get_answer("Hello!")
for chunk in stream_answer("Hello!"):
    print(chunk)
```

## Notes
- API keys are not stored in code; ensure env vars are set.
- The Wikipedia tool uses `k=1` by default; adjust in `app/tools.py` as needed.
