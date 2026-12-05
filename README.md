# Python RAG Pipeline

Local RAG stack: markdown ingest → Postgres/pgvector + full-text search → hybrid RRF retrieval → Ollama tool-calling agent.

## Prerequisites

- Python 3.11+
- [Ollama](https://ollama.com/) with models pulled:
  - `ollama pull nomic-embed-text`
  - `ollama pull llama3.2`
- Postgres with the [pgvector](https://github.com/pgvector/pgvector) extension enabled

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# edit DATABASE_URL in .env
```

## Usage

From the project root (so imports resolve):

```bash
# 1. Create tables
python database/create_tables.py

# 2. Ingest the sample resume (runs only when this file is executed directly)
python -m embeddings.embed

# 3. Chat with the agent
python query.py
```

## Layout

| Path | Role |
|------|------|
| `embeddings/` | Load file, chunk, embed, ingest |
| `database/` | SQLAlchemy engine, models, table bootstrap |
| `retrieval/` | Vector search, keyword search, RRF fusion |
| `agent/` | CLI agent with `search_knowledge_base` tool |
| `query.py` | Entry point that starts the agent |

## Notes

- Ingest currently **deletes all existing chunks** then inserts the new set.
- Embedding model: `nomic-embed-text`. Chat model: `llama3.2`.
