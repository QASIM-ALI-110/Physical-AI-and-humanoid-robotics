# Feature Specification: Physical AI & Humanoid Robotics Platform

**Feature Branch**: `1-robotics-platform`
**Created**: 2025-12-04
**Status**: Draft
**Input**: User description: "# Technical Specification: Physical AI & Humanoid Robotics Platform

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
    * **Input:** `{ "content": string, "target_lang": "urdu" }`
    * **Output:** `{ "translated_content": string }`

### 3.2 Database Schema (Neon Postgres)
* **Table:** `users`
    * `id`: UUID (PK)
    * `email`: String
    * `background`: String (e.g., "Python Developer", "Mechanical Engineer")
    * `created_at`: Timestamp

### 3.3 Vector Database (Qdrant)
* **Collection Name:** `textbook_knowledge`
* **Vector Size:** 1536 (assuming OpenAI embeddings)
* **Payload:** `{ "page_content": string, "chapter": string, "url": string }`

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
"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Authenticate and Personalize Content (Priority: P1)

As a user, I want to sign up or sign in to the platform, provide my software and hardware background, and then be able to personalize the textbook content based on my background knowledge.

**Why this priority**: User authentication is foundational for personalized and interactive features. Personalized content enhances the learning experience significantly.

**Independent Test**: A user can successfully sign up/sign in, update their background, and trigger content personalization for a chapter, viewing the rewritten content.

**Acceptance Scenarios**:

1.  **Given** I am a new user, **When** I navigate to the platform and click "Sign Up", **Then** I am presented with a registration form including a field for my software and hardware background.
2.  **Given** I am a registered user, **When** I click "Sign In" and provide valid credentials, **Then** I am successfully logged in and my user session is maintained.
3.  **Given** I am a logged-in user with a specified background, **When** I am viewing a chapter and click the "Personalize" button, **Then** the chapter content is rewritten to better suit my background.
4.  **Given** I am a logged-in user, **When** I update my software and hardware background, **Then** my profile is updated, and future personalizations reflect this change.

---

### User Story 2 - Interact with RAG Chatbot (Priority: P1)

As a user, I want to interact with a chatbot that can answer my questions about the textbook content in a context-aware manner, using the book as its ground truth.

**Why this priority**: The RAG chatbot provides immediate support and deepens understanding of the material, a core feature of an "AI-Native Textbook".

**Independent Test**: A user can open the chat widget, ask questions related to the textbook content, and receive accurate, context-aware answers.

**Acceptance Scenarios**:

1.  **Given** I am on any page of the textbook, **When** I click the floating chat button, **Then** a chat window appears, allowing me to type queries.
2.  **Given** I have asked a question related to the textbook content, **When** the chatbot processes my query, **Then** it provides an accurate and relevant answer based on the book's content.
3.  **Given** I have an ongoing conversation with the chatbot, **When** I ask follow-up questions, **Then** the chatbot maintains context and provides relevant responses.

---

### User Story 3 - Translate Content to Urdu (Priority: P2)

As a user, I want to be able to translate the current chapter content into Urdu with a single click.

**Why this priority**: Provides accessibility for a broader audience, aligning with the project's goal of reaching diverse learners.

**Independent Test**: A user can navigate to a chapter, click the "Translate to Urdu" button, and see the chapter content updated to Urdu.

**Acceptance Scenarios**:

1.  **Given** I am viewing any chapter, **When** I click the "Translate to Urdu" button, **Then** the entire chapter content is translated and displayed in Urdu.
2.  **Given** I am viewing a translated chapter, **When** I click the "Translate to English" (or original language) button, **Then** the chapter content reverts to its original language.

---

### Edge Cases

- What happens when a user tries to personalize content without being logged in or without a background specified?
- How does the system handle an API endpoint failure (e.g., chat, personalize, translate)?
- What happens if the RAG ingestion script encounters an unreadable file or an error during embedding generation?
- How does the chat widget behave on different screen sizes and mobile devices?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The platform MUST provide a monorepo structure with `/docs-web` for the frontend, `/api-server` for the backend, and `/scripts` for utilities.
- **FR-002**: The frontend MUST be a Docusaurus v3 application using React and MDX.
- **FR-003**: The frontend MUST include an `AuthButton.tsx` component to handle user sign-up/sign-in.
- **FR-004**: The `AuthButton.tsx` component MUST store user state, including "Software & Hardware Background" information, in LocalStorage or React Context.
- **FR-005**: The frontend MUST include a `ChatWidget.tsx` component as a floating button opening a chat window.
- **FR-006**: The `ChatWidget.tsx` component MUST connect to the `/api/chat` endpoint for chatbot interactions.
- **FR-007**: The frontend MUST include a `PersonalizeControl.tsx` component as a button at the top of MDX pages.
- **FR-08**: The `PersonalizeControl.tsx` component MUST send the current page content and the logged-in user's background to the `/api/personalize` endpoint.
- **FR-009**: The frontend MUST include a `TranslateControl.tsx` component as a button to toggle Urdu translation.
- **FR-010**: The `TranslateControl.tsx` component MUST connect to the `/api/translate` endpoint for translation services.
- **FR-011**: The main Docusaurus `<Layout>` MUST be wrapped to include the `AuthButton` in the Navbar and the `ChatWidget` globally.
- **FR-012**: The backend MUST be built using FastAPI with Python 3.10+.
- **FR-013**: The backend MUST expose a `POST /api/chat` endpoint that accepts a query and history, embeds the query, searches Qdrant, retrieves context, and generates an LLM response.
- **FR-014**: The backend MUST expose a `POST /api/personalize` endpoint that accepts content and user background, and rewrites content based on the background using an LLM.
- **FR-015**: The backend MUST expose a `POST /api/translate` endpoint that accepts content and a target language ("urdu"), and returns translated content.
- **FR-016**: The database MUST include a `users` table with `id` (UUID, PK), `email` (String), `background` (String), and `created_at` (Timestamp) fields.
- **FR-017**: The vector database MUST be Qdrant with a collection named `textbook_knowledge`.
- **FR-018**: The `textbook_knowledge` Qdrant collection MUST store vectors of size 1536 (assuming OpenAI embeddings).
- **FR-019**: The `textbook_knowledge` Qdrant collection payload MUST include `page_content` (string), `chapter` (string), and `url` (string).
- **FR-020**: A Python script (`/scripts/ingest.py`) MUST crawl the `/docs-web/docs` folder, read `.md` and `.mdx` files, chunk text (overlap 200 chars, chunk size 1000), generate embeddings, and upsert them to Qdrant Cloud.
- **FR-021**: The RAG ingestion script MUST be runnable whenever book content is updated.
- **FR-022**: The Docusaurus custom CSS MUST utilize a "Cyberpunk/Robotics" aesthetic with dark mode as default.
- **FR-023**: The chat widget MUST be responsive and function correctly on mobile devices.

### Key Entities *(include if feature involves data)*

- **User**: Represents a platform user with attributes like ID, email, software/hardware background, and creation timestamp.
- **Textbook Knowledge (Qdrant Document)**: Represents a chunk of content from the textbook, stored as a vector with its page content, chapter, and URL.
- **Chat History**: A list of past queries and responses to maintain conversation context.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can successfully register and log in within 60 seconds.
- **SC-002**: Personalized content generation for a typical chapter completes within 5 seconds.
- **SC-003**: Chatbot responses to user queries are provided within 3 seconds, 90% of the time.
- **SC-004**: Urdu translation of a typical chapter completes within 5 seconds.
- **SC-005**: The RAG ingestion script successfully processes and updates the Qdrant index for all new/modified content within 10 minutes of execution.
- **SC-006**: The platform achieves a user satisfaction score of at least 85% for the personalization and chatbot features.
- **SC-007**: The chat widget is fully functional and visually consistent across major mobile devices (iOS/Android).
