# Quickstart Guide: AI-Native Textbook on Physical AI & Humanoid Robotics

This guide will help you set up the development environment and get the AI-Native Textbook running locally.

## 1. Prerequisites

Ensure you have the following installed:

-   **Node.js**: Version 18 or higher. [Download Node.js](https://nodejs.org/en/download/)
-   **npm**: Comes with Node.js.
-   **Python**: Version 3.10 or higher. [Download Python](https://www.python.org/downloads/)
-   **Git**: For cloning the repository. [Download Git](https://git-scm.com/downloads)

## 2. Clone the Repository

```bash
git clone https://github.com/your-username/ai-robotics-textbook.git
cd ai-robotics-textbook
```

## 3. Install Docusaurus Dependencies

```bash
npm install
```

## 4. Run the Docusaurus Development Server

```bash
npm start
```

This will start a local development server and open the textbook in your browser at `http://localhost:3000`.

## 5. Running Python Examples

The Python examples for ROS 2, NVIDIA Isaac, and VLA are located in the `python-examples/` directory. Each subdirectory contains specific setup instructions (e.g., ROS 2 environment, Isaac Sim installation).

Navigate to the relevant subdirectory and follow its `README.md` (if available) for detailed instructions.

For general Python dependencies, it is recommended to create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
pip install -r requirements.txt # If a requirements.txt file exists
```

## 6. Building for Deployment

To build the static HTML files for deployment (e.g., to GitHub Pages):

```bash
npm run build
```

The built files will be located in the `build/` directory.
