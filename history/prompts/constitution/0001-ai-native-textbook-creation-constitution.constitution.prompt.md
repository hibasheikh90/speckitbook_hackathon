---
id: 0001
title: AI-Native Textbook Creation Constitution
stage: constitution
date: 2025-12-04
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /sp.constitution
labels: ["project-setup", "constitution"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
null
---

## Prompt

/sp.constitution

Project: AI-Native Textbook Creation on Physical AI & Humanoid Robotics

Core principles:
- Accuracy: All textbook content (ROS 2, Gazebo/Unity, NVIDIA Isaac, VLA) must be verified against official documentation, tutorials, and authoritative sources.
- Clarity: Content must be structured for students with foundational AI knowledge; explanations should be clear, concise, and engaging.
- Reproducibility: All code snippets, examples, and simulations included in the book must be runnable and replicable.
- Modularity: Chapters and sections must be logically organized to reflect course modules (ROS 2, Digital Twin, Isaac, VLA).
- Accessibility: Book must be deployable on GitHub Pages or Vercel using Docusaurus.

Key standards:
- Chapter structure: Introduction → Concepts → Code Examples → Exercises → Summary.
- Citation format: APA style for all external references.
- Code compatibility: Python scripts must run with ROS 2 Humble/Iron, Gazebo, and NVIDIA Isaac Sim.
- Content formatting: Follow Docusaurus Markdown conventions; include tables, images, and diagrams where applicable.
- Version control: All edits and updates tracked via GitHub; commit messages must be descriptive.

Constraints:
- Minimum chapters: 4 modules + capstone project.
- Word count per chapter: 1,500–3,000 words.
- All content must be deployable via Docusaurus on GitHub Pages or Vercel.


Success criteria:
- Complete book covering all modules and capstone project.
- Fully formatted Docusaurus deployment accessible online.
- All examples and simulations reproducible by students.
- Clear and structured chapter layout with visuals, code, and exercises.

## Response snapshot

Created the project constitution file at .specify/memory/constitution.md and a Prompt History Record for this action.

## Outcome

- ✅ Impact: Constitution document created successfully.
- 🧪 Tests: N/A
- 📁 Files: 1 file created: .specify/memory/constitution.md
- 🔁 Next prompts: Proceed with feature specification or planning.
- 🧠 Reflection: Successfully established project constitution. Next step is to proceed with feature specification.

## Evaluation notes (flywheel)

- Failure modes observed: N/A
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
