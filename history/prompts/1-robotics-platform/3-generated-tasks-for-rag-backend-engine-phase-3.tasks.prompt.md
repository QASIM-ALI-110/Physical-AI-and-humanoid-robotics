---
id: 3
title: Generated Tasks for RAG Backend Engine (Phase 3)
stage: tasks
date: 2025-12-05
surface: agent
model: claude-opus-4-5-20251101
feature: 1-robotics-platform
branch: 1-robotics-platform
user: unknown
command: /sp.tasks
labels: ["rag-backend", "tasks"]
links:
  spec: specs/1-robotics-platform/spec.md
  ticket: null
  adr: null
  pr: null
files:
- specs/1-robotics-platform/tasks.md
tests: null
---

## Prompt

```text
# Current Task: Phase 3 - RAG Backend Engine (The Brain)

## Objective
Set up the Intelligence Layer. We need to ingest the book content into a Vector Database (Qdrant) and create an API endpoint that answers questions based on that content.

## Context
We are working in `api-server/` and `scripts/`. We need to use OpenAI for embeddings/generation and Qdrant for storage.

## Instructions
1.  **Environment Setup:**
    - Create a `.env` file in `api-server/` with placeholders (do not use real keys yet if not available):
      ```
      OPENAI_API_KEY=""
      QDRANT_URL=""
      QDRANT_API_KEY=""
      ```
    - Update `api-server/main.py` to load these using `python-dotenv`.

2.  **Ingestion Script (`scripts/ingest.py`):**
    - Create a Python script that:
      1. Walks through `docs-web/docs/` recursively to find `.md` and `.mdx` files.
      2. Reads the content and splits it into chunks of approx 1000 characters.
      3. Uses `OpenAI` client (text-embedding-3-small) to generate embeddings.
      4. Upserts these vectors into Qdrant Cloud (Collection name: "textbook").
      - *Note:* Add a simple `if __name__ == "__main__":` block to run it.

3.  **Chat Endpoint (`api-server/main.py`):**
    - Add a POST endpoint `/api/chat`.
    - **Input Model:** `class ChatRequest(BaseModel): message: str`
    - **Logic:**
      1. Receive user message.
      2. Generate embedding for the message.
      3. Search Qdrant for the top 3 similar content chunks.
      4. Construct a System Prompt: "You are a helpful AI tutor for a Robotics Textbook. Use the following context to answer the user's question."
      5. Call OpenAI ChatCompletion (gpt-4o-mini).
      6. Return the response.

## Definition of Done
- `scripts/ingest.py` is created.
- `api-server/main.py` has the `/api/chat` endpoint logic i
```

## Response snapshot

```text
The tasks for Phase 3: RAG Backend Engine (The Brain) have been generated and saved to D:\physical AL & Humaniod Robotics\specs\1-robotics-platform\tasks.md.

Summary of tasks.md:
*   Total Tasks (Phase 3): 4 tasks (T014-T017)
*   Updated `tasks.md` with new phase and dependencies.
*   Format Validation: All generated tasks adhere to the required checklist format.
```

## Outcome

- ✅ Impact: Tasks generated for RAG backend engine setup.
- 🧪 Tests: No tests were generated for this phase.
- 📁 Files: `specs/1-robotics-platform/tasks.md` modified.
- 🔁 Next prompts: Implement the generated tasks.
- 🧠 Reflection: PHR created successfully after generating tasks for Phase 3.

## Evaluation notes (flywheel)

- Failure modes observed: `create-phr.sh` script not found/executable. Used fallback to create PHR manually.
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Ensure `create-phr.sh` or similar bash scripts are executable in Windows environment or adjust workflow to avoid direct bash script execution.
