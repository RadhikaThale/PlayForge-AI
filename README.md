
# PlayForge AI
### Personalized LLM-Based Game Idea & Content Generation Engine

PlayForge AI is an AI-powered application that understands user interests and generates personalized game concepts using locally hosted Large Language Models.

## Features

- User interest profiling
- Personalized game idea generation
- Prompt engineering
- Structured JSON generation
- Content quality evaluation
- Baseline vs optimized prompt comparison
- User feedback collection
- Generation history and analytics
- Response latency measurement

## Technology Stack

- Python
- Streamlit
- Ollama
- Llama 3.2 3B
- SQLite
- Pandas
- Plotly

## Architecture

User Input
    |
Interest Profiling
    |
Prompt Engineering
    |
Local LLM (Ollama)
    |
Game Content Generation
    |
Quality Evaluation
    |
User Feedback
    |
Database and Analytics

## Installation

1. Install Python 3.12.
2. Install Ollama.
3. Download the model:

   ollama pull llama3.2:3b

4. Clone the repository.
5. Create virtual environment:

   python -m venv .venv

6. Activate:

   .venv\Scripts\Activate.ps1

7. Install dependencies:

   pip install -r requirements.txt

8. Run application:

   streamlit run app.py

## Evaluation

The application evaluates:
- Relevance
- Creativity heuristic
- Feasibility
- Completeness
- Overall quality score

It also compares baseline and optimized prompts.

## Database

SQLite stores:
- Generated concepts
- User preferences
- Evaluation scores
- Response latency
- User ratings and comments
## 🎥 Project Demo

Watch PlayForge AI in action:

[▶️ Click here to watch the demo](

https://github.com/user-attachments/assets/18772b62-ff91-490a-898c-7e052b36c5ce

)

