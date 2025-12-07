# Data Model: AI-Native Textbook

## Entities

### Module
- **Description**: Represents a logical section of the textbook with specific learning objectives.
- **Fields**:
    - `id`: Unique identifier (e.g., `module1-ros2`)
    - `title`: Title of the module (e.g., "The Robotic Nervous System (ROS 2)")
    - `chapters`: List of Chapter entities belonging to this module.

### Chapter
- **Description**: A subdivision within a module, following the specified structure (Introduction → Concepts → Code Examples → Exercises → Summary).
- **Fields**:
    - `id`: Unique identifier (e.g., `ros2-introduction`)
    - `title`: Title of the chapter (e.g., "Introduction to ROS 2")
    - `content`: Markdown content of the chapter.
    - `code_examples`: List of Code Example entities.
    - `exercises`: List of Exercise entities.

### Code Example
- **Description**: Reproducible code snippets demonstrating concepts.
- **Fields**:
    - `id`: Unique identifier.
    - `title`: Title or description of the code example.
    - `language`: Programming language (e.g., `python`, `javascript`)
    - `file_path`: Relative path to the code file (e.g., `python-examples/ros2-nodes/simple_publisher.py`)
    - `description`: Explanation of the code example.

### Exercise
- **Description**: Practical tasks for users to apply learned knowledge.
- **Fields**:
    - `id`: Unique identifier.
    - `title`: Title or description of the exercise.
    - `instructions`: Markdown content of the exercise instructions.
    - `solution_path`: Optional relative path to a solution file.

### Robot Model (URDF/SDF)
- **Description**: Digital representation of a physical robot.
- **Fields**:
    - `id`: Unique identifier.
    - `name`: Name of the robot model.
    - `format`: `URDF` or `SDF`.
    - `file_path`: Relative path to the model file.
    - `description`: Description of the robot model.

### Digital Twin
- **Description**: A virtual replica of a physical robot system.
- **Fields**:
    - `id`: Unique identifier.
    - `name`: Name of the digital twin simulation.
    - `environment`: Simulation environment (e.g., `Gazebo`, `Unity`).
    - `robot_model`: Reference to a Robot Model entity.
    - `description`: Description of the digital twin setup.
