"""Centralized configuration settings for the FAQz chatbot."""

from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent

# Dataset configuration
DATA_PATH = BASE_DIR / "data" / "faqs.csv"
REQUIRED_COLUMNS = ("question", "answer")

# NLP & Matching configuration
# SIMILARITY_THRESHOLD controls the trade-off between precision and recall:
# - Higher values (e.g., 0.45+) reduce false matches on unrelated queries,
#   but may trigger fallbacks for heavily reworded questions.
# - Lower values (e.g., 0.20) match more reworded queries,
#   but increase the risk of returning a loosely related answer.
SIMILARITY_THRESHOLD = 0.30
MAX_INPUT_LENGTH = 500
NGRAM_RANGE = (1, 2)
SUBLINEAR_TF = True

# Secondary character n-gram TF-IDF settings for typo resilience
CHAR_NGRAM_RANGE = (3, 5)
CHAR_SIMILARITY_WEIGHT = 0.25
CHAR_ONLY_MIN_SCORE = 0.45

TOP_SUGGESTIONS = 3

# User-facing messages
APP_TITLE = "FAQz – AI-Powered FAQ Chatbot"
APP_SUBTITLE = (
    "Ask a question in plain English and get the most relevant answer "
    "from our online store FAQ knowledge base."
)
WELCOME_MESSAGE = (
    "Hi! I'm **FAQz**, your FAQ assistant. Ask me anything about orders, "
    "shipping, returns, refunds, payments, or your account!"
)
FALLBACK_MESSAGE = (
    "I'm sorry, I couldn't find that information in our current FAQ database. "
    "Please try rephrasing your question or ask about topics like orders, "
    "shipping, returns, payments, or account settings."
)
EMPTY_INPUT_MESSAGE = "Please enter a question so I can help you."
TOO_LONG_INPUT_MESSAGE = (
    f"Your question is too long. Please keep it under {MAX_INPUT_LENGTH} characters."
)

# Sample questions shown in the UI sidebar
SAMPLE_QUESTIONS = [
    "How do I reset my password?",
    "What is your refund policy?",
    "Do you offer international shipping?",
    "How can I track my order?",
    "Why is my promo code not working?",
]
