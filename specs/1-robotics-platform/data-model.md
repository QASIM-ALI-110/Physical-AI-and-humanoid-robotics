# Data Model: Physical AI & Humanoid Robotics Platform

This document outlines the key entities and their attributes, relationships, and validation rules for the Physical AI & Humanoid Robotics Platform, extracted from the feature specification (`spec.md`).

## 1. User
Represents a platform user who can authenticate, personalize content, and interact with the chatbot.

**Source:** Neon Serverless Postgres `users` table.

### Attributes:
*   `id` (UUID): Primary Key. Unique identifier for the user. (FR-016)
*   `email` (String): User's email address. Must be unique. (FR-016)
*   `background` (String): User's software and hardware background. Used for content personalization. Can be empty. (FR-004, FR-016)
*   `created_at` (Timestamp): Timestamp of user account creation. (FR-016)

### Relationships:
*   A user can generate multiple personalized content versions.
*   A user can have multiple chat interactions.

### Validation Rules:
*   `id`: Automatically generated UUID.
*   `email`: Valid email format, unique, not null.
*   `background`: Optional string, max length TBD.
*   `created_at`: Automatically generated on creation, not null.

## 2. Textbook Knowledge (Qdrant Document)
Represents a chunk of content from the textbook, stored as a vector for RAG chatbot retrieval and personalization/translation services.

**Source:** Qdrant Cloud `textbook_knowledge` collection.

### Attributes (Payload):
*   `page_content` (String): The textual content of the chunk. (FR-019)
*   `chapter` (String): The chapter the content belongs to. (FR-019)
*   `url` (String): The URL of the source page in the Docusaurus frontend. (FR-019)

### Relationships:
*   Multiple `Textbook Knowledge` documents comprise a single chapter.
*   Used by the RAG Chatbot, Personalization Agent, and Translation Agent.

### Validation Rules:
*   `page_content`: Not null, should contain meaningful text.
*   `chapter`: Not null, must correspond to a valid chapter in the syllabus.
*   `url`: Valid URL format, not null.
*   Vector size: 1536 (assuming OpenAI embeddings). (FR-018)

## 3. Chat History
Represents the conversational context for an ongoing interaction with the RAG chatbot.

**Source:** In-memory for current session or persistent store (TBD if multi-session history is required).

### Attributes:
*   `query` (String): The user's question or input.
*   `response` (String): The chatbot's generated answer.
*   `timestamp` (Timestamp): When the interaction occurred.
*   `context` (List of Strings/Objects): Retrieved relevant textbook knowledge chunks used to generate the response.

### Relationships:
*   Associated with a specific user session.

### Validation Rules:
*   `query`: Not null.
*   `response`: Not null.
*   `timestamp`: Automatically generated.
*   `context`: Can be empty if no relevant context is found.