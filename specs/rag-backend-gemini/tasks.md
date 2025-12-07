# Feature: RAG Backend (Switched to Google Gemini)

## Objective
Implement the Intelligence Layer using Google Gemini API instead of OpenAI. We need to ingest book content into Qdrant and answer questions using Gemini 1.5 Flash.

## Context
Working in `api-server/` and `scripts/`.
**Important:** Gemini Embeddings usually have 768 dimensions. Ensure Qdrant collection is created with this size.

---

## Phase 1: Setup

- [ ] T001 Update dependencies in api-server/requirements.txt
- [ ] T002 Update environment variables in api-server/.env

---

## Phase 2: Ingestion Script Development

- [ ] T003 Implement Gemini API configuration in scripts/ingest.py
- [ ] T004 Implement markdown file reading from docs-web/docs in scripts/ingest.py
- [ ] T005 Implement text chunking (approx 1000 chars) in scripts/ingest.py
- [ ] T006 Implement Gemini embeddings generation using `models/text-embedding-004` (or `embedding-001`) in scripts/ingest.py
- [ ] T007 Re-create Qdrant collection "textbook" with `size=768` in scripts/ingest.py
- [ ] T008 Upsert vectors into Qdrant in scripts/ingest.py

---

## Phase 3: Chat Endpoint Development

- [ ] T009 Initialize Gemini: `model = genai.GenerativeModel('gemini-1.5-flash')` in api-server/main.py
- [ ] T010 Create `/api/chat` endpoint in api-server/main.py
- [ ] T011 Implement user message embedding using Gemini embedding model in api-server/main.py
- [ ] T012 Implement Qdrant search for top 3 context chunks in api-server/main.py
- [ ] T013 Create prompt: "Context: {context} \n Question: {question}" in api-server/main.py
- [ ] T014 Generate response using `model.generate_content` in api-server/main.py
- [ ] T015 Return `{"response": text}` from `/api/chat` endpoint in api-server/main.py

---

## Dependencies
All tasks within each phase can be performed in parallel. Phases must be completed sequentially:
- Phase 1 (Setup) -> Phase 2 (Ingestion Script Development) -> Phase 3 (Chat Endpoint Development)

---

## Parallel Execution Examples

### Phase 1
- `T001` and `T002` can be worked on in parallel.

### Phase 2
- `T003`, `T004`, `T005`, `T006`, `T007`, and `T008` can be worked on in parallel once Phase 1 is complete.

### Phase 3
- `T009`, `T010`, `T011`, `T012`, `T013`, `T014`, and `T015` can be worked on in parallel once Phase 2 is complete.

---

## Implementation Strategy
- Implement an MVP first by focusing on getting the core functionality of ingestion and chat working.
- Deliver incrementally by completing each phase and verifying its functionality before moving to the next.

---

## Definition of Done
- `api-server/requirements.txt` is updated.
- `scripts/ingest.py` uses Gemini embeddings.
- `api-server/main.py` uses Gemini 1.5 Flash for chat.