---
id: 1
title: Initial Technical Specification
stage: spec
date: 2025-12-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: robotics-platform
branch: 1-robotics-platform
user: unknown
command: /sp.specify
labels: ["specification", "initial-feature"]
links:
  spec: specs/1-robotics-platform/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/1-robotics-platform/spec.md
  - specs/1-robotics-platform/checklists/requirements.md
tests:

---

## Prompt

# Technical Specification: Physical AI & Humanoid Robotics Platform

## 1. Project Structure (Monorepo)
The project will follow a monorepo structure to keep documentation (frontend) and logic (backend) separate but cohesive.
* `/docs-web`: The Docusaurus frontend application.
* `/api-server`: The FastAPI backend for RAG, Auth, and Agents.
* `/scripts`: Utility scripts for data ingestion (RAG).

## 2. Frontend Specification (Docusaurus)
**Framework:** Docusaurus v3 (React + MDX)

### 2.1 Custom Components (Interactive UI)
Create these React components in `/docs-web/src/components/`:
* `AuthButton.tsx`: Handles Sign-up/Sign-in using Better-Auth. Needs to store user state (specifically "Background" info) in LocalStorage/Context.
* `ChatWidget.tsx`: Floating button opening a chat window. Connects to `/api/chat`.
* `PersonalizeControl.tsx`: Button injected at the top of MDX pages. Sends current page content + user background to `/api/personalize`.
* `TranslateControl.tsx`: Button to toggle Urdu translation. Connects to `/api/translate`.

### 2.2 Integration in Layout
* Wrap the main Docusaurus `<Layout>` to include `AuthButton` in the Navbar and `ChatWidget` globally.

## 3. Backend Specification (FastAPI)
**Framework:** FastAPI
**Python Version:** 3.10+

### 3.1 API Endpoints
* `POST /api/chat`:
    * **Input:** `{ "query": string, "history": list }`
    * **Process:** Embed query -> Search Qdrant -> Retrieve context -> LLM Generation.
    * **Output:** `{ "response": string }`
* `POST /api/personalize`:
    * **Input:** `{ "content": string, "user_background": string }`
    * **Process:** LLM rewrites content based on background (e.g., "Explain ROS2 to a Web Developer").
    * **Output:** `{ "personalized_content": string }`
* `POST /api/translate`:
    * **Input:** `{ "content": string, "target_lang\": \"urdu\" }`
    * **Output:** `{ "translated_content\": string }`

### 3.2 Database Schema (Neon Postgres)
* **Table:** `users`
    * `id`: UUID (PK)
    * `email`: String
    * `background`: String (e.g., "Python Developer", "Mechanical Engineer")
    * `created_at`: Timestamp

### 3.3 Vector Database (Qdrant)
* **Collection Name:** `textbook_knowledge`
* **Vector Size:** 1536 (assuming OpenAI embeddings)
* **Payload:** `{ "page_content\": string, "chapter\": string, "url\": string }`

## 4. Development Workflow & Scripts

### 4.1 RAG Ingestion Script (`/scripts/ingest.py`)
A Python script that:
1.  Crawls the `/docs-web/docs` folder.
2.  Reads all `.md` and `.mdx` files.
3.  Chunks text (overlap 200 chars, chunk size 1000).
4.  Generates embeddings.
5.  Upserts to Qdrant Cloud.
*Run this script whenever book content is updated.*
**Theme:** Use a "Cyberpunk/Robotics" aesthetic for the Docusaurus custom CSS (dark mode default).
* **Responsiveness:** Chat widget must work on mobile.

## Response snapshot

The technical specification for "Physical AI & Humanoid Robotics Platform" has been created and written to `specs/1-robotics-platform/spec.md`. A corresponding specification quality checklist has been generated at `specs/1-robotics-platform/checklists/requirements.md` and validated. While the spec accurately reflects the user's detailed technical input, some checklist items related to avoiding implementation details and writing for non-technical stakeholders were marked as FAIL due to the highly technical nature of the provided input.

## Outcome

- ✅ Impact: Specification created and validated.
- 🧪 Tests: N/A
- 📁 Files: Created `specs/1-robotics-platform/spec.md` and `specs/1-robotics-platform/checklists/requirements.md`.
- 🔁 Next prompts: User can now proceed with `/sp.clarify` or `/sp.plan`.
- 🧠 Reflection: Successfully created spec and checklist, handled script failure by using agent-native file operations.

## Evaluation notes (flywheel)

- Failure modes observed: `create-phr.sh` script not found.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment: Ensure `create-phr.sh` is available or improve agent's ability to locate scripts and use them properly from Bash.