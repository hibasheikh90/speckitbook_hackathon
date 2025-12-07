# Tasks: AI-Native Textbook on Physical AI & Humanoid Robotics

**Input**: Design documents from `/specs/002-ai-robotics-textbook/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not explicitly requested for TDD, but some tasks imply testing/verification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `ai-robotics-textbook/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Initialize Docusaurus project in `ai-robotics-textbook/`
- [ ] T002 Configure Docusaurus `docusaurus.config.js` with basic settings for the textbook
- [ ] T003 [P] Create base directories: `ai-robotics-textbook/docs/` and `ai-robotics-textbook/python-examples/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create `_category_.json` and `index.md` for `docs/module1-ros2/`
- [ ] T005 Create `_category_.json` and `index.md` for `docs/module2-digital-twin/`
- [ ] T006 Create `_category_.json` and `index.md` for `docs/module3-ai-robot-brain/`
- [ ] T007 Create `_category_.json` and `index.md` for `docs/module4-vla/`
- [ ] T008 Create `index.md` for `docs/capstone/`
- [ ] T009 Implement chapter structure (Introduction → Concepts → Code Examples → Exercises → Summary) within `docs/module1-ros2/index.md`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Explore ROS 2 Fundamentals (Priority: P1) 🎯 MVP

**Goal**: Users can learn the basics of ROS 2, its architecture, and core components through theoretical explanations and practical Python examples. They can also complete hands-on exercises to reinforce their understanding.

**Independent Test**: Can be fully tested by reading Module 1's content and successfully running its Python code examples and completing the provided exercises.

### Implementation for User Story 1

- [ ] T010 [US1] Draft content: Introduction to ROS 2 architecture in `docs/module1-ros2/index.md`
- [ ] T011 [US1] Draft content: Explanations of nodes, topics, services, and actions in `docs/module1-ros2/index.md`
- [ ] T012 [P] [US1] Create Python example: Simple ROS 2 publisher in `python-examples/ros2-nodes/simple_publisher.py`
- [ ] T013 [P] [US1] Create Python example: Simple ROS 2 subscriber in `python-examples/ros2-nodes/simple_subscriber.py`
- [ ] T014 [US1] Embed Python examples (T012, T013) into `docs/module1-ros2/index.md`
- [ ] T015 [US1] Draft exercise: Create a simple ROS 2 node description in `docs/module1-ros2/index.md`
- [ ] T016 [US1] Draft exercise: Publish/subscription demo description in `docs/module1-ros2/index.md`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Simulate Digital Twins (Priority: P1)

**Goal**: Users can understand the concepts of physics simulation and robot description formats (URDF/SDF). They can also learn to visualize and simulate humanoid robots with sensors in environments like Gazebo and Unity.

**Independent Test**: Can be fully tested by reading Module 2's content, understanding simulation concepts, and successfully simulating a humanoid robot in Gazebo with integrated sensors as per the exercises.

### Implementation for User Story 2

- [ ] T017 [US2] Draft content: Explanations of physics simulation, gravity, collisions, sensor simulation in `docs/module2-digital-twin/index.md`
- [ ] T018 [US2] Introduce URDF/SDF robot description formats in `docs/module2-digital-twin/index.md`
- [ ] T019 [US2] Provide Unity visualization tutorials content in `docs/module2-digital-twin/index.md`
- [ ] T020 [P] [US2] Create example: Humanoid robot URDF/SDF model in `python-examples/gazebo-sims/humanoid.urdf`
- [ ] T021 [P] [US2] Create Python script: Simulate humanoid robot in Gazebo using `python-examples/gazebo-sims/simulate_humanoid.py`
- [ ] T022 [US2] Embed robot model (T020) and simulation script (T021) into `docs/module2-digital-twin/index.md`
- [ ] T023 [US2] Draft exercise: Simulate a humanoid robot in Gazebo description in `docs/module2-digital-twin/index.md`
- [ ] T024 [P] [US2] Create Python script: Integrate LiDAR and IMU sensors in Gazebo using `python-examples/gazebo-sims/integrate_sensors.py`
- [ ] T025 [US2] Embed sensor integration script (T024) into `docs/module2-digital-twin/index.md`
- [ ] T026 [US2] Draft exercise: Integrate sensors like LiDAR and IMUs description in `docs/module2-digital-twin/index.md`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Implement AI-Robot Brain (Priority: P2)

**Goal**: Users can understand NVIDIA Isaac Sim and Isaac ROS fundamentals, including VSLAM, navigation, and path planning for humanoids. They can also complete exercises to train perception pipelines and implement navigation tasks.

**Independent Test**: Can be fully tested by reading Module 3's content, understanding NVIDIA Isaac concepts, and successfully completing exercises like training a perception pipeline and implementing navigation tasks.

### Implementation for User Story 3

- [ ] T027 [US3] Draft content: NVIDIA Isaac Sim and Isaac ROS fundamentals in `docs/module3-ai-robot-brain/index.md`
- [ ] T028 [US3] Draft content: VSLAM, navigation, and path planning for humanoids in `docs/module3-ai-robot-brain/index.md`
- [ ] T029 [P] [US3] Create Python script: Train a perception pipeline example in `python-examples/isaac-scripts/perception_pipeline.py`
- [ ] T030 [P] [US3] Create Python script: Implement navigation task example in `python-examples/isaac-scripts/navigation_task.py`
- [ ] T031 [US3] Embed Python scripts (T029, T030) into `docs/module3-ai-robot-brain/index.md`
- [ ] T032 [US3] Draft exercise: Train a perception pipeline description in `docs/module3-ai-robot-brain/index.md`
- [ ] T033 [US3] Draft exercise: Implement navigation tasks description in `docs/module3-ai-robot-brain/index.md`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Develop Vision-Language-Action Systems (Priority: P1 - Capstone)

**Goal**: Users can integrate voice commands with robotic actions using technologies like OpenAI Whisper and cognitive planning with LLMs. This module culminates in a capstone project to build an autonomous humanoid that responds to voice commands, navigates, recognizes objects, and manipulates its environment.

**Independent Test**: Can be fully tested by understanding VLA integration, building a mini VLA demo, and successfully implementing the Capstone Project's requirements for an autonomous humanoid.

### Implementation for User Story 4

- [ ] T034 [US4] Draft content: Voice-to-Action integration using OpenAI Whisper in `docs/module4-vla/index.md`
- [ ] T035 [US4] Draft content: LLMs translating commands to ROS 2 actions in `docs/module4-vla/index.md`
- [ ] T036 [P] [US4] Create Python script: Mini VLA demo with simulated robot in `python-examples/vla-demos/mini_vla_demo.py`
- [ ] T037 [US4] Embed mini VLA demo script (T036) into `docs/module4-vla/index.md`
- [ ] T038 [US4] Draft exercise: Build a mini VLA demo description in `docs/module4-vla/index.md`
- [ ] T039 [US4] Draft content: Capstone Project - Autonomous Humanoid with voice command, path planning, obstacle navigation, object recognition, and manipulation in `docs/capstone/index.md`
- [ ] T040 [P] [US4] Create Python scripts: Capstone project components (e.g., voice_command.py, path_planner.py, object_recognizer.py, manipulator.py) in `python-examples/vla-demos/capstone/`
- [ ] T041 [US4] Embed capstone project components (T040) into `docs/capstone/index.md`

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T042 [P] Implement `FR-004`: Add diagrams, images, and tables for clarity across `docs/`
- [ ] T043 Implement `FR-005`: Configure GitHub Pages deployment for Docusaurus in `docusaurus.config.js`
- [ ] T044 Document `FR-006`: Digital Twin Workstation requirements in `docs/`
- [ ] T045 Document `FR-007`: Edge AI kit instructions in `docs/`
- [ ] T046 Document `FR-008`: Robot Lab options (Proxy, Miniature Humanoid) in `docs/`
- [ ] T047 Implement `FR-009`: Plan and create a demo video (≤ 90 seconds) showcasing book functionality
- [ ] T048 Verify `quickstart.md` instructions are accurate and complete

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P1 - Capstone)**: Can start after Foundational (Phase 2) - Synthesizes all prior knowledge.

### Within Each User Story

- Models before services (where applicable)
- Services before endpoints (where applicable)
- Core implementation before embedding/integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- Once Foundational phase completes, User Story 1, 2, 3, and 4 can theoretically start in parallel (if team capacity allows), though US4 builds on previous modules.
- Tasks within a story marked [P] can run in parallel (e.g., creating multiple code examples).
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all parallel tasks for User Story 1
Task: "Create Python example: Simple ROS 2 publisher in python-examples/ros2-nodes/simple_publisher.py"
Task: "Create Python example: Simple ROS 2 subscriber in python-examples/ros2-nodes/simple_subscriber.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4 (can start, but benefits from A, B, C progressing)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence