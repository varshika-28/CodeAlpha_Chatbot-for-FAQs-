<div align="center">

# 🤖 FAQz – AI-Powered FAQ Chatbot

**Ask a question in plain English and get the most relevant answer from a predefined FAQ dataset, powered by NLP and similarity matching.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![NLTK](https://img.shields.io/badge/NLP-NLTK-154F5B)
![scikit-learn](https://img.shields.io/badge/ML-scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas&logoColor=white)
![Internship](https://img.shields.io/badge/CodeAlpha-Internship%20Project-blueviolet)

</div>

---

> **📌 Implementation status**
> All core source files (`app.py`, `chatbot.py`, `preprocessing.py`, `config.py`), the FAQ dataset (`data/faqs.csv`), unit tests (`tests/test_chatbot.py`), and `requirements.txt` have been implemented. See Sections 9–14 for the exact file structure, setup commands, and NLP pipeline.

---

## 📑 Table of Contents

1. [Project Title and Introduction](#1-project-title-and-introduction)
2. [Project Overview](#2-project-overview)
3. [Problem Statement](#3-problem-statement)
4. [Objectives](#4-objectives)
5. [Key Features](#5-key-features)
6. [How the Chatbot Works](#6-how-the-chatbot-works)
7. [Technologies Used](#7-technologies-used)
8. [Project Architecture / Workflow](#8-project-architecture--workflow)
9. [Project Folder Structure](#9-project-folder-structure)
10. [Installation Requirements](#10-installation-requirements)
11. [Step-by-Step Installation Instructions](#11-step-by-step-installation-instructions)
12. [How to Run the Application](#12-how-to-run-the-application)
13. [Example Questions and Expected Responses](#13-example-questions-and-expected-responses)
14. [NLP Techniques Used](#14-nlp-techniques-used)
15. [Future Enhancements](#15-future-enhancements)
16. [Limitations](#16-limitations)
17. [CodeAlpha Internship Project Information](#17-codealpha-internship-project-information)
18. [Author Information](#18-author-information)

---

## 1. Project Title and Introduction

**FAQz** is a simple, beginner-friendly FAQ chatbot. Instead of making users scroll through a long list of Frequently Asked Questions, FAQz lets them type a question in their own words. The chatbot then finds the closest matching question in its FAQ dataset and returns the stored answer.

FAQz uses classical **Natural Language Processing (NLP)** and **similarity matching**. It does **not** use deep learning, generative AI, or any external AI API. Every answer comes directly from the predefined FAQ dataset.

---

## 2. Project Overview

| Item | Details |
|------|---------|
| **Project Name** | FAQz – AI-Powered FAQ Chatbot |
| **Type** | Retrieval-based FAQ chatbot |
| **Approach** | Text preprocessing → TF-IDF vectorization → cosine similarity matching |
| **Interface** | Web-based chat interface built with Streamlit |
| **Data Source** | A predefined FAQ dataset (questions and answers) handled with Pandas |
| **Answer Source** | Only answers stored in the dataset (no text is generated) |

FAQz compares the user's question with every FAQ question in the dataset. It selects the one with the highest similarity score and shows its answer.

---

## 3. Problem Statement

Websites, services and organizations often have long FAQ pages. This creates a few problems:

- Users must **manually search** through many questions to find what they need.
- Users phrase questions in **different ways** than the FAQ page does, so keyword search often fails.
- Support teams spend time answering the **same common questions** repeatedly.

There is a need for a lightweight tool that understands a user's question well enough to return the most relevant predefined answer quickly and automatically.

---

## 4. Objectives

- Build a chatbot that answers user questions from a predefined FAQ dataset.
- Apply NLP preprocessing techniques to clean and normalize text.
- Use **TF-IDF** and **cosine similarity** to find the best-matching FAQ entry.
- Provide a clean, easy-to-use chat interface with Streamlit.
- Keep the project simple, explainable and easy for beginners to understand and extend.

---

## 5. Key Features

| Feature | Description | Status |
|---------|-------------|--------|
| 💬 Chat interface | Web-based UI built with Streamlit (`app.py`) | Implemented |
| 🧹 Text preprocessing | Lowercasing, contraction normalization, punctuation removal, tokenization, negation-preserving stop-word removal, and noun/verb lemmatization using NLTK (`preprocessing.py`) | Implemented |
| 📊 TF-IDF vectorization | Word-level (`1–2` n-grams, sublinear TF) + character-level (`char_wb` `3–5` n-grams) TF-IDF using Scikit-learn (`chatbot.py`) | Implemented |
| 🎯 Similarity matching | Cosine similarity with configurable threshold (`0.30`) and deterministic tie-breaking (`chatbot.py`) | Implemented |
| 📚 Dataset-driven answers | 52 online-store FAQs across 9 categories stored in `data/faqs.csv` and loaded with Pandas | Implemented |
| 🛟 Fallback response | Polite fallback message (with optional related-question suggestions) when no FAQ meets the similarity threshold | Implemented |
| 🔌 Offline matching | No external AI API or generative model is used | Implemented |

---

## 6. How the Chatbot Works

1. **Load the FAQ dataset** – Pandas reads the stored question–answer pairs.
2. **Preprocess the FAQ questions** – NLTK cleans and normalizes the text.
3. **Build the TF-IDF model** – Scikit-learn converts the cleaned FAQ questions into numerical vectors.
4. **Receive a user question** – The user types a message in the Streamlit chat interface.
5. **Preprocess the user question** – The same cleaning steps are applied.
6. **Vectorize the user question** – The question is converted into a TF-IDF vector using the same model.
7. **Compute cosine similarity** – The user's vector is compared with every FAQ question vector.
8. **Select the best match** – The FAQ with the highest similarity score is chosen.
9. **Respond** – If the score is high enough, the matching answer is shown. Otherwise a fallback message is shown.

### 🔎 What is TF-IDF?

**TF-IDF** stands for **Term Frequency – Inverse Document Frequency**. It is a way of turning text into numbers by scoring how important each word is.

- **Term Frequency (TF):** how often a word appears in a piece of text. A word that appears often in a question is likely important to that question.
- **Inverse Document Frequency (IDF):** how rare a word is across *all* FAQ questions. Very common words get a lower weight, and rare, distinctive words get a higher weight.

Multiplying the two gives each word a score. Words that are frequent in one question but rare across the dataset (such as *"refund"* or *"password"*) get the most weight.

### 📐 What is Cosine Similarity?

**Cosine similarity** measures how similar two TF-IDF vectors are by looking at the **angle** between them.

- A score of **1** means the texts point in the same direction (very similar).
- A score of **0** means they share no important words (not similar).

FAQz calculates this score between the user's question and every FAQ question, then picks the highest one.

---

## 7. Technologies Used

| Technology | Purpose in FAQz |
|------------|-----------------|
| ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white) | Core programming language |
| ![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?logo=streamlit&logoColor=white) | Chatbot user interface |
| ![NLTK](https://img.shields.io/badge/-NLTK-154F5B) | Text preprocessing (tokenization, stop-word removal, etc.) |
| ![scikit-learn](https://img.shields.io/badge/-scikit--learn-F7931E?logo=scikitlearn&logoColor=white) | TF-IDF vectorization and cosine similarity |
| ![Pandas](https://img.shields.io/badge/-Pandas-150458?logo=pandas&logoColor=white) | Loading and handling the FAQ dataset |

---

## 8. Project Architecture / Workflow

The diagram below shows the planned flow of data through FAQz.

```mermaid
flowchart TD
    A[📚 FAQ Dataset<br/>Questions + Answers] --> B[🐼 Load with Pandas]
    B --> C[🧹 Preprocess FAQ Questions<br/>NLTK]
    C --> D[📊 Build TF-IDF Matrix<br/>Scikit-learn]

    U[👤 User types a question<br/>Streamlit UI] --> E[🧹 Preprocess User Question<br/>NLTK]
    E --> F[📊 Convert to TF-IDF Vector]
    D --> G[🎯 Cosine Similarity<br/>User vector vs FAQ vectors]
    F --> G

    G --> H{Best score ≥ threshold?}
    H -- Yes --> I[✅ Show matching FAQ answer]
    H -- No --> J[🛟 Show fallback message]

    I --> K[💬 Display in chat window]
    J --> K
```

---

## 9. Project Folder Structure

```text
FAQz/
│
├── app.py                 # Streamlit application (chat interface)
├── chatbot.py             # TF-IDF vectorization, cosine similarity, and matching logic
├── preprocessing.py       # NLTK text preprocessing pipeline
├── config.py              # Centralized settings (paths, threshold, messages)
├── data/
│   └── faqs.csv           # FAQ dataset (question, answer, category columns)
├── tests/
│   └── test_chatbot.py    # Pytest unit and integration tests
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── PRD.md                 # Product Requirements Document
└── .gitignore             # Files to exclude from version control
```

---

## 10. Installation Requirements

Before you begin, make sure you have the following:

| Requirement | Details |
|-------------|---------|
| **Python** | Version 3.9 or higher (recommended) |
| **pip** | Python package manager (comes with Python) |
| **Git** | Optional, needed only to clone the repository |
| **Internet access** | Needed once to install packages and download NLTK data |

**Python libraries (`requirements.txt`):**

```text
streamlit>=1.32.0
nltk>=3.8.1
scikit-learn>=1.4.0
pandas>=2.2.0
pytest>=8.0.0
```

---

## 11. Step-by-Step Installation Instructions

### Step 1: Get the project

```bash
git clone <your-repository-url>
cd FAQz
```

> Replace `<your-repository-url>` with the actual link to your repository. If you downloaded a ZIP file instead, extract it and open the folder in your terminal.

### Step 2: Create a virtual environment (recommended)

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### Step 4: Install the dependencies

```bash
pip install -r requirements.txt
```

Or install the libraries manually:

```bash
pip install streamlit nltk scikit-learn pandas
```

### Step 5: Download the required NLTK data

`preprocessing.py` automatically downloads missing NLTK resources on first run, or you can pre-download them manually:

```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
```

---

## 12. How to Run the Application

From the project root folder (with your virtual environment activated), run:

```bash
streamlit run app.py
```

To run the automated test suite:

```bash
pytest -v
```

Streamlit will start a local server and usually open the app in your browser at:

```text
http://localhost:8501
```

If the browser does not open automatically, copy the link from the terminal and paste it into your browser. To stop the app, press `Ctrl + C` in the terminal.

---

## 13. Example Questions and Expected Responses

> **(Placeholder)** The examples below are **illustrative only**. They assume a sample FAQ dataset about an online store. Actual questions, answers and responses will depend on the contents of your `faqs.csv`.

| User Question | Matched FAQ (Example) | Expected Response (Example) |
|---------------|-----------------------|-----------------------------|
| "How can I reset my password?" | How do I reset my password? | Click on *Forgot Password* on the login page and follow the instructions sent to your email. |
| "What is your refund policy?" | What is your return and refund policy? | Items can be returned within 30 days of purchase for a full refund. |
| "Do you ship internationally?" | Do you offer international shipping? | Yes, we ship to selected countries. Shipping charges vary by destination. |
| "asdf qwerty xyz" | *No close match* | Sorry, I couldn't find a relevant answer. Please try rephrasing your question. |

---

## 14. NLP Techniques Used

| Technique | Library | What it does |
|-----------|---------|--------------|
| **Lowercasing & Contraction Expansion** | Python / `re` | Normalizes case and expands contractions (e.g., `"isn't"` → `"is not"`) |
| **Punctuation removal** | Python / `re` | Removes symbols and extra whitespace |
| **Tokenization** | NLTK (`word_tokenize`) | Splits sentences into individual words |
| **Stop-word removal** | NLTK | Removes common noise words while preserving negations (`no`, `not`, `nor`, `never`) |
| **Lemmatization** | NLTK (`WordNetLemmatizer`) | Reduces nouns and verbs to their base form (e.g., `"returning"` → `"return"`, `"items"` → `"item"`) |
| **Word + Char TF-IDF** | Scikit-learn | Word n-grams `(1, 2)` + `char_wb` `(3, 5)` with `sublinear_tf=True` for semantic keyword weighting and typo resilience |
| **Cosine similarity** | Scikit-learn | Measures vector similarity (`0.0` to `1.0`) against `SIMILARITY_THRESHOLD = 0.30` |

### Verified Test Results

- **Pytest suite:** `36 passed in 11.48s` (`pytest -v`), covering preprocessing, dataset validation, exact matching, reworded questions, text/typo variations, unrelated/empty/long inputs, deterministic tie-breaking, and an 18-query evaluation benchmark.
- **Threshold evaluation (`0.30`):** `17/18 (94.4%)` overall accuracy (`13/14` in-domain, `4/4` out-of-domain fallback).
- **Streamlit health check:** Verified `streamlit run app.py` starts cleanly (`/_stcore/health` returned `200 ok`).

---

## 15. Future Enhancements

These are **ideas for future work** and are **not** currently implemented:

- 🔝 Show the top 3 closest FAQ matches instead of only one.
- 🧠 Try semantic similarity with word embeddings for better understanding of meaning.
- 📝 Add a feature to add, edit or upload FAQs from within the app.
- 🌐 Support multiple languages.
- 🧾 Keep and display chat history.
- 👍 Add a feedback button ("Was this helpful?") to improve the dataset.
- ☁️ Deploy the app online (for example, on Streamlit Community Cloud).
- 🧪 Add automated tests to measure matching accuracy.

---

## 16. Limitations

- **Limited to the dataset:** FAQz can only answer questions that exist in its FAQ dataset. It cannot answer new or unrelated questions.
- **Keyword-based matching:** TF-IDF compares words, not meaning. Questions with the same meaning but very different wording may not match well (for example, "cost" vs. "price" if both are not in the data).
- **No context memory:** Each question is treated independently, so follow-up questions are not understood.
- **Spelling mistakes:** Misspelled words may reduce the similarity score.
- **Threshold sensitivity:** A fixed similarity threshold can occasionally give a wrong match or an unnecessary fallback message.
- **Not generative:** The chatbot does not write new answers. It only retrieves stored ones.

---

## 17. CodeAlpha Internship Project Information

This project was developed as part of an internship with **CodeAlpha**.

| Item | Details |
|------|---------|
| **Organization** | CodeAlpha |
| **Internship Domain** | `<Your internship domain, e.g., Artificial Intelligence>` *(placeholder)* |
| **Task** | Build an FAQ chatbot using NLP and similarity matching |
| **Project Name** | FAQz – AI-Powered FAQ Chatbot |
| **Internship Duration** | `<Start date – End date>` *(placeholder)* |

---

## 18. Author Information

| Item | Details |
|------|---------|
| **Name** | `<Your Full Name>` *(placeholder)* |
| **Role** | Intern, CodeAlpha |
| **Email** | `<your.email@example.com>` *(placeholder)* |
| **GitHub** | `<https://github.com/your-username>` *(placeholder)* |
| **LinkedIn** | `<https://linkedin.com/in/your-profile>` *(placeholder)* |

---

<div align="center">

⭐ If you found this project helpful, consider giving it a star!

*Built with Python, Streamlit, NLTK, Scikit-learn and Pandas.*

</div>
