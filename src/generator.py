import google.generativeai as genai

from src.config import GEMINI_API_KEY
from src.database import search_facts
from src.search import get_live_cricket_news

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Load Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")


def generate_quiz(difficulty):
    """
    Generate Cricket quiz using:
    1. ChromaDB (Historical Facts)
    2. DuckDuckGo (Latest News)
    3. Gemini AI
    """

    # Retrieve historical facts
    db_results = search_facts("Cricket World Cup history ICC records")

    historical_context = "\n".join(db_results)

    # Retrieve latest cricket news
    latest_news = get_live_cricket_news()

    # Combine contexts
    context = f"""
==============================
HISTORICAL CRICKET FACTS
==============================

{historical_context}

==============================
LATEST CRICKET NEWS
==============================

{latest_news}
"""

    prompt = f"""
You are an expert Cricket Quiz Generator.

Generate exactly FIVE multiple-choice questions.

Sport: Cricket
Difficulty: {difficulty}

Use ONLY the provided context.

Do NOT hallucinate.
Do NOT make up facts.

For every question provide:

Question:
A.
B.
C.
D.

Correct Answer:

Explanation:

Context:

{context}
"""

    response = model.generate_content(prompt)

    return response.text