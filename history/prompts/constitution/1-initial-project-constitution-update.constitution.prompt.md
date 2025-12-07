---
id: 1
title: Initial Project Constitution Update
stage: constitution
date: 2025-12-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: unknown
command: /sp.constitution
labels: ["constitution","initial-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:

---

## Prompt

# Project Constitution: Physical AI & Humanoid Robotics Textbook

## 1. Project Overview
[cite_start]We are building an "AI-Native Textbook" for teaching a course on "Physical AI & Humanoid Robotics"[cite: 3].
[cite_start]The goal is to bridge the digital brain and physical body using ROS 2, Gazebo, NVIDIA Isaac, and VLA (Vision-Language-Action) models[cite: 30, 34].

## 2. Tech Stack & Architecture
* [cite_start]**Framework:** Docusaurus (React-based static site generator)[cite: 12].
* [cite_start]**Deployment:** GitHub Pages[cite: 12].
* [cite_start]**AI Writing Tools:** Claude Code & Spec-Kit Plus[cite: 13].
* **RAG Chatbot Backend:**
    * Language: Python (FastAPI).
    * AI Framework: OpenAI Agents/ChatKit SDKs.
    * Database: Neon Serverless Postgres.
    * Vector DB: Qdrant Cloud (Free Tier).
    * [cite_start]Functionality: Context-aware answers based on book content[cite: 15].
* [cite_start]**Authentication:** Better-Auth (for Signup/Signin)[cite: 19].

## 3. Core Features & Requirements (The "Must-Haves")
1.  [cite_start]**Unified Book Project:** A seamless integration of text and interactive AI components[cite: 11].
2.  [cite_start]**RAG Chatbot Integration:** Embedded widget to answer user queries using the book as ground truth[cite: 14].
3.  **User Authentication:** Implement Signup/Signin. [cite_start]During signup, collect user "Software & Hardware Background"[cite: 19].
4.  [cite_start]**Personalization Agent:** A button at the start of each chapter to rewrite/summarize content based on the logged-in user's background[cite: 21].
5.  [cite_start]**Translation Agent:** A button to translate the current chapter into Urdu[cite: 22].

## 4. Course Syllabus (Content Structure)
The book must follow this module structure exactly:
* **Module 1: The Robotic Nervous System (ROS 2)**
    * [cite_start]Nodes, Topics, Services, rclpy, URDF for humanoids[cite: 35, 36].
* **Module 2: The Digital Twin (Gazebo & Unity)**
    * [cite_start]Physics simulation, gravity, collisions, rendering, sensors (LiDAR, Depth Cameras)[cite: 37, 38, 39].
* **Module 3: The AI-Robot Brain (NVIDIA Isaac)**
    * [cite_start]Isaac Sim (Synthetic Data), Isaac ROS (VSLAM), Nav2 (Path planning)[cite: 40, 41].
* **Module 4: Vision-Language-Action (VLA)**
    * [cite_start]Voice-to-Action (Whisper), Cognitive Planning (LLMs to ROS 2 actions), Capstone Project (Autonomous Humanoid)[cite: 42, 43].

## 5. Coding Standards
* **Frontend:** Use React functional components for interactive elements (Chatbot, Auth buttons) embedded in MDX files.
* **Style:** Clean, professional, and academic layout.
* **Documentation:** All code snippets (ROS 2, Python) inside the book must be accurate and runnable.

## 6. Implementation Strategy
* **Phase 1:** Setup Docusaurus skeleton and scaffold all chapter files based on the Syllabus.
* **Phase 2:** Generate detailed technical content for Modules 1-4 using Claude's knowledge base.
* **Phase 3:** Develop the Fa


## Response snapshot

Updated the project constitution to version 1.0.0 based on the provided content. This includes project overview, tech stack, core features, syllabus, coding standards, and a partial implementation strategy. Manual follow-ups are required for template alignment and completing the implementation strategy.

## Outcome

- ✅ Impact: Constitution updated with new project details.
- 🧪 Tests: N/A
- 📁 Files: Modified .specify/memory/constitution.md
- 🔁 Next prompts: User will address follow-up tasks.
- 🧠 Reflection: Successfully updated the constitution and generated summary for user.

## Evaluation notes (flywheel)

- Failure modes observed: create-phr.sh script not found. Used agent-native tool instead.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment: Ensure create-phr.sh is available or improve agent's ability to locate scripts.
