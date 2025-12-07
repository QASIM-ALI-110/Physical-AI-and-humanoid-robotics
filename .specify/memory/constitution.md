<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- Modified principles: All principles and sections are significantly modified or replaced.
- Added sections: Project Overview, Tech Stack & Architecture, Core Features & Requirements (The 'Must-Haves'), Course Syllabus (Content Structure), Implementation Strategy (partial).
- Removed sections: Original generic Core Principles, SECTION_2_NAME, SECTION_3_NAME are replaced by specific content.
- Templates requiring updates:
    - .specify/templates/plan-template.md: ✅ updated / ⚠ pending
    - .specify/templates/spec-template.md: ✅ updated / ⚠ pending
    - .specify/templates/tasks-template.md: ✅ updated / ⚠ pending
    - .specify/templates/commands/*.md: ✅ updated / ⚠ pending
- Follow-up TODOs:
    - Complete "Phase 3" of "Implementation Strategy".
    - Review and refine Governance rules if specific project rules are defined.
-->
# Project Constitution: Physical AI & Humanoid Robotics Textbook

## 1. Project Overview
We are building an "AI-Native Textbook" for teaching a course on "Physical AI & Humanoid Robotics".
The goal is to bridge the digital brain and physical body using ROS 2, Gazebo, NVIDIA Isaac, and VLA (Vision-Language-Action) models.

## 2. Tech Stack & Architecture
* **Framework:** Docusaurus (React-based static site generator).
* **Deployment:** GitHub Pages.
* **AI Writing Tools:** Claude Code & Spec-Kit Plus.
* **RAG Chatbot Backend:**
    * Language: Python (FastAPI).
    * AI Framework: OpenAI Agents/ChatKit SDKs.
    * Database: Neon Serverless Postgres.
    * Vector DB: Qdrant Cloud (Free Tier).
    * Functionality: Context-aware answers based on book content.
* **Authentication:** Better-Auth (for Signup/Signin).

## 3. Core Features & Requirements (The "Must-Haves")
1.  **Unified Book Project:** A seamless integration of text and interactive AI components.
2.  **RAG Chatbot Integration:** Embedded widget to answer user queries using the book as ground truth.
3.  **User Authentication:** Implement Signup/Signin. During signup, collect user "Software & Hardware Background".
4.  **Personalization Agent:** A button at the start of each chapter to rewrite/summarize content based on the logged-in user's background.
5.  **Translation Agent:** A button to translate the current chapter into Urdu.

## 4. Course Syllabus (Content Structure)
The book must follow this module structure exactly:
* **Module 1: The Robotic Nervous System (ROS 2)**
    * Nodes, Topics, Services, rclpy, URDF for humanoids.
* **Module 2: The Digital Twin (Gazebo & Unity)**
    * Physics simulation, gravity, collisions, rendering, sensors (LiDAR, Depth Cameras).
* **Module 3: The AI-Robot Brain (NVIDIA Isaac)**
    * Isaac Sim (Synthetic Data), Isaac ROS (VSLAM), Nav2 (Path planning).
* **Module 4: Vision-Language-Action (VLA)**
    * Voice-to-Action (Whisper), Cognitive Planning (LLMs to ROS 2 actions), Capstone Project (Autonomous Humanoid).

## 5. Coding Standards
* **Frontend:** Use React functional components for interactive elements (Chatbot, Auth buttons) embedded in MDX files.
* **Style:** Clean, professional, and academic layout.
* **Documentation:** All code snippets (ROS 2, Python) inside the book must be accurate and runnable.

## 6. Implementation Strategy
* **Phase 1:** Setup Docusaurus skeleton and scaffold all chapter files based on the Syllabus.
* **Phase 2:** Generate detailed technical content for Modules 1-4 using Claude's knowledge base.
* **Phase 3:** Develop the Fa

## Governance
Constitution supersedes all other practices; Amendments require documentation, approval, migration plan.
All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance.

**Version**: 1.0.0 | **Ratified**: 2025-12-04 | **Last Amended**: 2025-12-04
