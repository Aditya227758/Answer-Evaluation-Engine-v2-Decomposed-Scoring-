# Answer Evaluation Engine (v2)

A modular web application designed to evaluate subjective student answers. Instead of giving a single, unexplained score, this engine extracts key concepts from a question and scores each part individually based on length and technical vocabulary.

### 🚀 Key Features:
* **Decomposed Scoring:** Breaks questions into sub-concepts and grades them line-by-line.
* **Transparent Feedback:** Generates a clear table showing exactly where points were earned or lost.
* **Lightweight Tech Stack:** Built with pure Python, FastAPI, and Vanilla JavaScript (No React/Heavy frameworks).
* **AI-Ready Architecture:** Designed with strict Separation of Concerns so the local scoring logic can easily be swapped for a real LLM API in the future.
