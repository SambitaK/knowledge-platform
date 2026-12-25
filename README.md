# Knowledge Platform

Simulated order events are generated continuously, cleaned, stored in PostgreSQL,
embedded into Qdrant, and queried through a Google ADK chat agent (RAG).

## Flow
generator -> cleaner -> PostgreSQL (records) + Qdrant (vectors) -> ADK agent -> chat UI

## Setup
1. Install PostgreSQL and create database `knowledge_platform`
2. Start Qdrant: `docker run -d --name qdrant -p 6333:6333 qdrant/qdrant`
3. `python -m venv venv` then activate it, then `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and `events_agent/.env.example` to `events_agent/.env`, then fill in your values

## Run
- Terminal 1: `python run_pipeline.py`
- Terminal 2: `adk web`, then open http://localhost:8000 and pick `events_agent`

## Files
- event_generator.py: simulated event source with messy records
- cleaner.py: validation and cleaning
- db.py: PostgreSQL storage
- vector_store.py: embeddings and Qdrant
- events_agent/agent.py: ADK agent and its tools