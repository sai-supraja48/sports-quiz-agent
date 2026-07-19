# AI-Powered Cricket Quiz Generation Agent

## Project Overview

This project is an AI-powered Cricket Quiz Generation Agent that generates multiple-choice cricket quizzes using Retrieval-Augmented Generation (RAG).

The application retrieves historical cricket facts from ChromaDB and recent cricket information using web search. It combines both sources with Google Gemini AI to generate accurate and engaging quiz questions.

## Features

- Cricket Quiz Generation
- Difficulty Levels (Easy, Medium, Hard)
- Retrieval-Augmented Generation (RAG)
- ChromaDB Vector Database
- Live Web Search
- Google Gemini AI Integration
- Regenerate Quiz
- Multiple Choice Questions with Answers and Explanations

## Technologies Used

- Python
- Streamlit
- Google Gemini AI
- ChromaDB
- DDGS (DuckDuckGo Search)
- Sentence Transformers

## Project Structure

```
sports-quiz-agent/

│
├── app.py
├── README.md
├── requirements.txt
├── .env
│
├── data/
│      sports_facts.json
│
├── chroma_db/
│
└── src/
       config.py
       database.py
       search.py
       generator.py
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/sai-supraja48/sports-quiz-agent.git
```

2. Navigate to the project folder

```bash
cd sports-quiz-agent
```

3. Create a virtual environment

```bash
python -m venv venv
```

4. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

5. Install the required packages

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your Gemini API key

```
GEMINI_API_KEY=YOUR_API_KEY
```

## Run the Project

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

## Output

The application allows the user to:

- Select Cricket difficulty level
- Generate 4–5 multiple-choice quiz questions
- View correct answers
- View explanations
- Regenerate new quizzes

## Author

Sai Supraja Annam
