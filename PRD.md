# 📄 Product Requirements Document (PRD)

# FAQz – AI-Powered FAQ Chatbot

> **Status note:** No application source code existed when this document was written, so every requirement describes the **planned** system. Nothing here should be read as already implemented. Items marked **(Placeholder)** must be filled in or confirmed by the project author. Values marked **(Initial value)** are starting points to be tuned during testing.

---

## Table of Contents

1. [Project Title](#1-project-title)
2. [Document Information](#2-document-information)
3. [Project Overview](#3-project-overview)
4. [Problem Statement](#4-problem-statement)
5. [Proposed Solution](#5-proposed-solution)
6. [Project Goals and Objectives](#6-project-goals-and-objectives)
7. [Target Users](#7-target-users)
8. [Functional Requirements](#8-functional-requirements)
9. [Non-Functional Requirements](#9-non-functional-requirements)
10. [Technology Stack and Justification](#10-technology-stack-and-justification)
11. [System Architecture](#11-system-architecture)
12. [Detailed Workflow](#12-detailed-workflow)
13. [NLP Processing Pipeline](#13-nlp-processing-pipeline)
14. [Dataset Requirements and Structure](#14-dataset-requirements-and-structure)
15. [User Interface Requirements](#15-user-interface-requirements)
16. [Error Handling](#16-error-handling)
17. [Testing Strategy](#17-testing-strategy)
18. [Expected Results](#18-expected-results)
19. [Project Constraints and Limitations](#19-project-constraints-and-limitations)
20. [Future Enhancements](#20-future-enhancements)
21. [Development Phases](#21-development-phases)
22. [Project Deliverables](#22-project-deliverables)

---

## 1. Project Title

**FAQz – AI-Powered FAQ Chatbot**

---

## 2. Document Information

| Field | Details |
|-------|---------|
| **Document Name** | Product Requirements Document – FAQz |
| **Version** | 1.0 (Draft) |
| **Status** | Draft – Planning stage; implementation not yet verified |
| **Project Type** | Retrieval-based FAQ chatbot (internship / learning project) |
| **Technology Domain** | Natural Language Processing (NLP), Information Retrieval, Web Application |
| **Author** | `<Your Full Name>` *(Placeholder)* |
| **Organization / Program** | CodeAlpha Internship *(Placeholder: confirm domain and dates)* |
| **Date** | `<Date>` *(Placeholder)* |

### Revision History

| Version | Date | Description | Author |
|---------|------|-------------|--------|
| 1.0 | `<Date>` | Initial draft of requirements | `<Author>` |

---

## 3. Project Overview

FAQz is an NLP-based FAQ chatbot. A user types a question in natural language, and the system returns the most relevant answer from a predefined collection of Frequently Asked Questions (FAQs) stored in a CSV file.

The system works by **retrieval**, not generation. It:

1. Cleans the text using NLTK.
2. Converts text to numerical vectors using TF-IDF.
3. Compares the user's question with every stored FAQ question using cosine similarity.
4. Displays the answer of the best match, or a fallback message if nothing is similar enough.

The interface is a simple chat page built with Streamlit. The project is intentionally small in scope so it can be built, explained and tested by a beginner.

---

## 4. Problem Statement

Organizations and websites usually publish FAQ pages. These have several weaknesses:

- Users must **scroll and read** many entries to find the one they need.
- Users **word questions differently** from the FAQ page, so simple keyword search often fails.
- Support staff spend time answering **repetitive questions**.

A lightweight tool is needed that accepts a question in everyday language and quickly returns the closest predefined answer.

---

## 5. Proposed Solution

FAQz will provide a web-based chat interface backed by a classical NLP matching engine.

| Aspect | Decision |
|--------|----------|
| **Approach** | Retrieval-based matching using TF-IDF and cosine similarity |
| **Knowledge source** | A single CSV file of question–answer pairs |
| **Answer behavior** | Returns only stored answers; never generates new text |
| **Interface** | Streamlit chat page |
| **Unmatched questions** | A fixed fallback message is shown when the best similarity score is below a configurable threshold |

### Out of Scope

The following are intentionally **not part of this project**: large language models (LLMs), deep learning, generative AI, external AI APIs, voice assistants, user accounts, and databases.

---

## 6. Project Goals and Objectives

### Goals

- Deliver a working FAQ chatbot that returns relevant answers for questions phrased in different ways.
- Demonstrate a clear, explainable NLP pipeline suitable for learning.

### Objectives

| ID | Objective | How it will be measured |
|----|-----------|-------------------------|
| O1 | Load FAQs from a CSV file | Dataset loads without errors on startup |
| O2 | Preprocess text using NLTK | Preprocessing produces clean token output for sample inputs |
| O3 | Build TF-IDF vectors using Scikit-learn | Matrix created for all FAQ questions |
| O4 | Retrieve the best match using cosine similarity | Correct FAQ returned for the test question set (see Section 17) |
| O5 | Handle unrelated questions gracefully | Fallback message shown instead of a wrong answer |
| O6 | Provide a simple chat UI | User can ask a question and read the answer in the browser |
| O7 | Keep code readable and documented | Modular code with comments and a README |

---

## 7. Target Users

| User Type | Description | Needs |
|-----------|-------------|-------|
| **End users** | Visitors or customers with a question about a product, service or institution | Quick, relevant answers without reading the full FAQ list |
| **Content maintainer** | Person who manages the FAQ data (may be the same as the developer) | Easy way to add or edit questions and answers in a CSV file |
| **Developer / learner** | Student or intern studying or extending the project | Clean, readable code and clear documentation |
| **Evaluator / mentor** | Reviewer of the internship project | Clear requirements, working demo and sound methodology |

---

## 8. Functional Requirements

Functional requirements describe **what the system must do**. Priority uses MoSCoW: **Must**, **Should**, **Could**.

### 8.1 User Question Input

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-1.1 | The system shall provide a text input where the user can type a question in natural language. | Must |
| FR-1.2 | The system shall allow the user to submit the question using the Enter key or a send action. | Must |
| FR-1.3 | The system shall ignore or reject empty or whitespace-only input and prompt the user to type a question. | Must |

### 8.2 FAQ Dataset Loading

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-2.1 | The system shall load the FAQ dataset from a CSV file using Pandas when the application starts. | Must |
| FR-2.2 | The system shall verify that the required columns (`question`, `answer`) exist. | Must |
| FR-2.3 | The system shall remove rows with missing questions or answers before processing. | Should |
| FR-2.4 | The system shall cache the loaded dataset and the trained TF-IDF model so they are not rebuilt on every user message. | Should |

### 8.3 Text Preprocessing

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-3.1 | The system shall apply the same preprocessing steps to both FAQ questions and user questions. | Must |
| FR-3.2 | The system shall convert text to lowercase. | Must |
| FR-3.3 | The system shall remove punctuation and special characters. | Must |
| FR-3.4 | The system shall split text into tokens using NLTK. | Must |
| FR-3.5 | The system shall remove English stop words using the NLTK stop-word list. | Must |
| FR-3.6 | The system should apply lemmatization (or stemming) to reduce words to a base form. *(Optional; decide during development.)* | Could |

### 8.4 TF-IDF Vectorization

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-4.1 | The system shall fit a TF-IDF vectorizer on the preprocessed FAQ questions. | Must |
| FR-4.2 | The system shall transform each incoming user question using the **same fitted vectorizer** (no refitting). | Must |
| FR-4.3 | The system shall handle user questions containing no known vocabulary words (producing an all-zero vector) without crashing. | Must |

### 8.5 Cosine Similarity Calculation

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-5.1 | The system shall compute the cosine similarity between the user question vector and every FAQ question vector. | Must |
| FR-5.2 | The system shall produce one similarity score between 0 and 1 for each FAQ entry. | Must |

### 8.6 Best Matching FAQ Retrieval

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-6.1 | The system shall identify the FAQ entry with the highest similarity score. | Must |
| FR-6.2 | The system shall compare that score with a configurable **similarity threshold** (Initial value: `0.30`, to be tuned during testing). | Must |
| FR-6.3 | If two entries tie, the system shall return the first one found in the dataset. | Should |
| FR-6.4 | The system could show the similarity score or the matched FAQ question to the user for transparency. | Could |

### 8.7 Chatbot Response Display

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-7.1 | The system shall display the user's question and the chatbot's answer in a chat-style layout. | Must |
| FR-7.2 | The system shall display the **stored answer** exactly as written in the dataset. | Must |
| FR-7.3 | The system should keep the conversation visible during the session (session-level history only). | Should |
| FR-7.4 | The system could display the matched FAQ question above the answer so users can see what was matched. | Could |

### 8.8 Handling Unmatched Questions

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-8.1 | If the highest similarity score is **below the threshold**, the system shall **not** display any FAQ answer. | Must |
| FR-8.2 | In that case, the system shall display a polite fallback message that tells the user no relevant answer was found and suggests rephrasing the question. | Must |
| FR-8.3 | The fallback message shall be configurable in one place in the code. | Should |
| FR-8.4 | The system could optionally list the top 2–3 closest FAQ questions as suggestions (see FR-8.5). | Could |
| FR-8.5 | If suggestions are shown, they shall be clearly labeled as "possibly related" and **not** presented as the answer. | Could |

**Proposed fallback message (Initial wording):**

> *"Sorry, I couldn't find a relevant answer to your question. Please try rephrasing it or ask something related to our FAQs."*

---

## 9. Non-Functional Requirements

Non-functional requirements describe **how well** the system must perform, not what it does.

### 9.1 Performance

| ID | Requirement |
|----|-------------|
| NFR-P1 | For a dataset of up to a few hundred FAQs, the system should return a response in **under 2 seconds** on a typical laptop *(target to be verified by testing)*. |
| NFR-P2 | The TF-IDF model shall be built once at startup (or cached), not on every query. |
| NFR-P3 | Application startup, including NLTK data and dataset loading, should complete within a reasonable time (target: under 10 seconds). |

### 9.2 Usability

| ID | Requirement |
|----|-------------|
| NFR-U1 | A first-time user shall be able to ask a question without any instructions beyond a short prompt. |
| NFR-U2 | Responses shall use clear, plain English. |
| NFR-U3 | The interface shall be readable on common desktop and laptop screen sizes. |

### 9.3 Reliability

| ID | Requirement |
|----|-------------|
| NFR-R1 | The application shall not crash on empty input, very long input, special characters, or text containing no known words. |
| NFR-R2 | The same question shall always produce the same answer for the same dataset (deterministic behavior). |
| NFR-R3 | Errors (e.g., missing dataset) shall produce a clear message rather than a raw stack trace in the UI. |

### 9.4 Maintainability

| ID | Requirement |
|----|-------------|
| NFR-M1 | The code shall be organized into separate modules (UI vs. NLP logic) with functions that do one job each. |
| NFR-M2 | Key settings (dataset path, threshold, fallback message) shall be defined in one place and not scattered through the code. |
| NFR-M3 | Functions shall include docstrings or comments, and a `requirements.txt` shall list dependencies. |
| NFR-M4 | FAQs shall be updated by editing the CSV file only, with no code changes required. |

### 9.5 Scalability

| ID | Requirement |
|----|-------------|
| NFR-S1 | The design shall support small-to-medium datasets (up to a few thousand FAQ entries) without architectural change. |
| NFR-S2 | Larger datasets or concurrent users are **out of scope** for this version. Scaling would require changes such as a different retrieval method or a deployed backend. |

---

## 10. Technology Stack and Justification

| Layer | Technology | Justification |
|-------|-----------|---------------|
| **Language** | Python 3.9+ | Beginner-friendly, with strong NLP and data libraries |
| **Frontend** | Streamlit | Builds a chat UI in pure Python; no HTML/JS knowledge needed; quick to run locally |
| **NLP preprocessing** | NLTK | Well-documented, beginner-friendly toolkit for tokenization, stop words and lemmatization |
| **Vectorization** | TF-IDF (`TfidfVectorizer`, Scikit-learn) | Simple, fast, explainable way to turn text into numbers; works well on small text collections without training data |
| **Similarity** | Cosine similarity (Scikit-learn) | Standard measure for comparing TF-IDF vectors; independent of text length |
| **Data handling** | Pandas | Easy reading and cleaning of CSV data |
| **Dataset** | CSV file | Human-readable, editable in any spreadsheet tool, no database needed |

**Why not more advanced tools?** LLMs, deep learning and external APIs would add cost, complexity and hidden behavior. A classical retrieval approach is easier to understand, test and explain, and it is suitable for this project's scope.

---

## 11. System Architecture

FAQz uses a simple **single-application, layered architecture**. All components run locally in one Python process.

| Layer | Responsibility | Planned Component |
|-------|----------------|-------------------|
| **Presentation layer** | Chat interface; collects input and shows output | Streamlit (`app.py`) |
| **Application / NLP layer** | Preprocessing, vectorization, similarity, threshold decision | Python module (`chatbot.py`) |
| **Data layer** | Stores FAQ question–answer pairs | CSV file (`data/faqs.csv`) loaded with Pandas |

### Architecture Diagram

```mermaid
flowchart LR
    subgraph UI["Presentation Layer (Streamlit)"]
        A[Chat Input]
        Z[Chat Display]
    end

    subgraph CORE["Application / NLP Layer (Python)"]
        B[Preprocessing<br/>NLTK]
        C[TF-IDF Vectorizer<br/>Scikit-learn]
        D[Cosine Similarity<br/>Scikit-learn]
        E{Score ≥ Threshold?}
    end

    subgraph DATA["Data Layer"]
        F[(faqs.csv)]
        G[Pandas DataFrame]
    end

    F --> G
    G -->|FAQ questions| B
    A -->|User question| B
    B --> C
    C --> D
    D --> E
    E -->|Yes: matched answer| Z
    E -->|No: fallback message| Z
    G -->|Answer lookup| E
```

### Proposed Project Folder Structure

> **(Planned)** Names may change during development.

```text
FAQz/
│
├── app.py                  # Streamlit UI and application entry point
├── chatbot.py              # Preprocessing, TF-IDF, similarity, matching logic
├── config.py               # (Optional) threshold, file path, fallback message
├── data/
│   └── faqs.csv            # FAQ dataset (question, answer)
├── tests/
│   └── test_chatbot.py     # (Planned) unit tests for NLP logic
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── PRD.md                  # This document
└── .gitignore              # Excludes venv, __pycache__, etc.
```

---

## 12. Detailed Workflow

### 12.1 Startup Workflow (runs once)

1. Application starts and checks that required NLTK resources are available.
2. FAQ CSV is loaded into a Pandas DataFrame and validated.
3. Every FAQ question is preprocessed.
4. A TF-IDF vectorizer is fitted on the preprocessed FAQ questions, producing the FAQ matrix.
5. The DataFrame, vectorizer and matrix are stored in memory (cached) for reuse.

### 12.2 Per-Question Workflow (runs for each user message)

```mermaid
sequenceDiagram
    actor User
    participant UI as Streamlit UI
    participant NLP as NLP Engine (chatbot.py)
    participant Data as FAQ Data (cached)

    User->>UI: Types a question
    UI->>UI: Validate input (not empty)
    UI->>NLP: Send question
    NLP->>NLP: Preprocess text (NLTK)
    NLP->>NLP: Transform with fitted TF-IDF vectorizer
    NLP->>Data: Compare with FAQ matrix (cosine similarity)
    Data-->>NLP: Similarity scores
    NLP->>NLP: Pick highest score and compare with threshold
    alt Score ≥ threshold
        NLP-->>UI: Matched answer
    else Score < threshold
        NLP-->>UI: Fallback message
    end
    UI-->>User: Display response in chat
```

### 12.3 Decision Logic (summary)

| Condition | System Action |
|-----------|---------------|
| Input is empty | Ask the user to type a question; do not run matching |
| Input has no known vocabulary (all-zero vector) | Show fallback message |
| Best score ≥ threshold | Show the matched FAQ answer |
| Best score < threshold | Show fallback message |

---

## 13. NLP Processing Pipeline

The same pipeline is applied to FAQ questions (at startup) and user questions (at query time) so both are compared fairly.

```mermaid
flowchart LR
    A[Raw Text] --> B[Lowercasing]
    B --> C[Punctuation Removal]
    C --> D[Tokenization]
    D --> E[Stop-Word Removal]
    E --> F[Lemmatization<br/>Optional]
    F --> G[Cleaned Text]
    G --> H[TF-IDF Vectorization]
    H --> I[Cosine Similarity]
```

### Role of Each Technique

| Step | Library | Role in FAQz | Example |
|------|---------|--------------|---------|
| **Lowercasing** | Python | Makes "Refund" and "refund" identical | `How To Reset` → `how to reset` |
| **Punctuation removal** | Python / `re` | Removes symbols that carry no matching value | `password?` → `password` |
| **Tokenization** | NLTK | Splits text into individual words so each can be scored | `reset my password` → `[reset, my, password]` |
| **Stop-word removal** | NLTK | Removes very common words (e.g., *the, is, my*) that add noise | `[reset, my, password]` → `[reset, password]` |
| **Lemmatization** *(optional)* | NLTK | Reduces words to a base form so "shipping" and "shipped" can match | `shipping` → `ship` |
| **TF-IDF vectorization** | Scikit-learn | Converts text to numerical vectors; gives more weight to distinctive words | See below |
| **Cosine similarity** | Scikit-learn | Scores how close two vectors are (0 to 1) | See below |

### TF-IDF Explained

- **Term Frequency (TF):** how often a word appears in a text.
- **Inverse Document Frequency (IDF):** how rare the word is across all FAQ questions. Rare words get higher weight.
- **TF-IDF = TF × IDF.** Distinctive words such as *refund* or *password* matter more than common words that appear in many FAQs.

### Cosine Similarity Explained

Cosine similarity measures the **angle** between two vectors. A score of **1** means very similar, and **0** means no shared important words. Because it measures direction rather than length, a short user question can still match a longer FAQ question.

### Pipeline Design Notes

- Optionally, `ngram_range=(1, 2)` can be tested in the vectorizer so short phrases (e.g., "reset password") are also considered. This is an experiment, not a requirement.
- The vectorizer must be **fitted only on FAQ questions** and then reused to transform user questions.
- A decision is needed on whether to also match against FAQ **answers** (Initial decision: match against questions only).

---

## 14. Dataset Requirements and Structure

### 14.1 File Format

| Property | Requirement |
|----------|-------------|
| **Format** | CSV (comma-separated values) |
| **Encoding** | UTF-8 |
| **Location** | `data/faqs.csv` *(planned)* |
| **Header row** | Required |
| **Minimum size** | At least 20 FAQ entries recommended for meaningful testing *(Initial value)* |

### 14.2 Columns

| Column | Type | Required | Description |
|--------|------|----------|-------------|
| `question` | Text | Yes | The FAQ question |
| `answer` | Text | Yes | The answer returned to the user |
| `category` | Text | No *(optional, future use)* | Topic label, e.g., "Shipping" |

### 14.3 Sample Structure *(Illustrative only)*

```csv
question,answer
How do I reset my password?,Click "Forgot Password" on the login page and follow the instructions sent to your email.
What is your refund policy?,Items can be returned within 30 days of purchase for a full refund.
Do you offer international shipping?,Yes. We ship to selected countries. Shipping charges vary by destination.
```

> The actual domain and content of the FAQs are a **(Placeholder)**: choose a topic (e.g., an online store, a college, or a software product) and write the entries accordingly.

### 14.4 Data Quality Rules

- Each question shall be unique and clearly worded.
- No row may have an empty `question` or `answer`.
- Answers should be concise and accurate.
- Where useful, include several differently worded versions of important questions to improve matching (as separate rows pointing to the same answer).
- Avoid very short or one-word questions, as these produce weak TF-IDF signals.

---

## 15. User Interface Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| UI-1 | The page shall display the application title **FAQz** and a short description. | Must |
| UI-2 | The page shall have a chat input box with a placeholder such as "Ask a question…". | Must |
| UI-3 | User messages and chatbot replies shall appear in a chat-style layout, visually distinguishing the two. | Must |
| UI-4 | An initial greeting or short instruction should be shown (e.g., "Hi! Ask me a question about our FAQs."). | Should |
| UI-5 | The fallback message shall be displayed in the same chat format as normal answers. | Must |
| UI-6 | A "Clear chat" control should reset the visible conversation. | Could |
| UI-7 | A sidebar could show an "About" section and a few sample questions. | Could |
| UI-8 | The interface shall use Streamlit's built-in components and keep styling minimal. | Must |

### Interface Sketch *(Planned)*

```text
┌───────────────────────────────────────────┐
│ 🤖 FAQz – AI-Powered FAQ Chatbot          │
│ Ask a question and get an instant answer. │
├───────────────────────────────────────────┤
│ 🤖  Hi! How can I help you today?         │
│                                           │
│                 How can I reset my   👤   │
│                 password?                 │
│                                           │
│ 🤖  Click "Forgot Password" on the        │
│     login page and follow the steps...   │
├───────────────────────────────────────────┤
│ [ Ask a question…                    ➤ ]  │
└───────────────────────────────────────────┘
```

---

## 16. Error Handling

| Scenario | Expected Behavior |
|----------|-------------------|
| **Empty or whitespace-only input** | Do not run matching; show a prompt asking the user to enter a question |
| **Dataset file missing** | Show a clear error message stating the file could not be found; stop safely |
| **Dataset missing required columns** | Show an error naming the missing columns |
| **Dataset empty or rows with missing values** | Drop invalid rows; if no valid rows remain, show an error |
| **NLTK resources not downloaded** | Attempt a one-time download or show instructions on how to download them |
| **Question contains only stop words or symbols** | After preprocessing the text is empty, so show the fallback message |
| **No vocabulary overlap with FAQs** | All similarity scores are 0, so show the fallback message |
| **Very long input** | Limit input length (Initial value: 500 characters) and inform the user |
| **Non-English or unsupported text** | Likely produces low scores, so show the fallback message (English is the supported language) |
| **Unexpected exception** | Show a friendly generic error message; log details to the console for debugging |

---

## 17. Testing Strategy

### 17.1 Testing Levels

| Level | Purpose | Method |
|-------|---------|--------|
| **Unit testing** | Verify individual functions (preprocessing, matching) | `pytest` or `unittest` on `chatbot.py` functions *(planned)* |
| **Integration testing** | Verify the full path: question → preprocessing → TF-IDF → similarity → response | Run sample questions through the full pipeline |
| **UI / manual testing** | Verify the Streamlit interface behaves correctly | Manual walkthrough in the browser |
| **Edge-case testing** | Verify robustness | Empty, long, special-character and unrelated inputs |

### 17.2 Sample Test Cases *(Planned; expected results to be confirmed against the final dataset)*

| ID | Test Input | Expected Result |
|----|-----------|-----------------|
| TC-01 | Exact FAQ question | Correct answer returned with a high score |
| TC-02 | Reworded version of an FAQ question | Correct answer returned |
| TC-03 | Question in uppercase with extra punctuation | Same answer as the normal version |
| TC-04 | Question with a minor typo | May still match; record the result *(known limitation)* |
| TC-05 | Unrelated question (e.g., "Who won the cricket match?") | Fallback message |
| TC-06 | Empty input | Prompt to enter a question; no matching run |
| TC-07 | Only symbols (e.g., `???!!!`) | Fallback message, no crash |
| TC-08 | Very long input | Length warning or safe handling, no crash |
| TC-09 | Missing CSV file | Clear error message |
| TC-10 | Same question asked twice | Identical answers (deterministic) |

### 17.3 Threshold Tuning

1. Prepare a set of test questions: some that should match and some that should not.
2. Run the questions at several thresholds (e.g., 0.2, 0.3, 0.4, 0.5).
3. Record how many correct matches and correct fallbacks each threshold produces.
4. Choose the threshold that balances wrong answers against unnecessary fallbacks, and record the decision.

### 17.4 Suggested Evaluation Metric

**Top-1 accuracy** = number of test questions where the correct FAQ was returned ÷ total test questions that have a matching FAQ. The target value is to be set after initial testing. For a small beginner dataset, a reasonable aim is high accuracy on exact and lightly reworded questions, with lower accuracy on heavily reworded ones.

---

## 18. Expected Results

When the project is complete, the following outcomes are expected:

- A working Streamlit chatbot that runs locally with a single command.
- Correct answers for exact and reasonably reworded versions of FAQ questions.
- A fallback message, rather than an incorrect answer, for unrelated questions.
- Stable behavior on empty, long and unusual inputs.
- Clear, modular code with documentation (README and this PRD).
- A short test report showing sample questions, results and the chosen similarity threshold.

> These are **expected outcomes** and goals. Actual results will be recorded after development and testing.

---

## 19. Project Constraints and Limitations

### Constraints

| Type | Constraint |
|------|-----------|
| **Technology** | Only the listed stack (Python, Streamlit, NLTK, Scikit-learn, Pandas) is used |
| **No external AI** | No LLMs, deep learning models, or external AI APIs |
| **Data** | Knowledge is limited to a manually prepared CSV dataset |
| **Time / scope** | Beginner-level internship project with a short timeline |
| **Deployment** | Runs locally; online deployment is not required |
| **Language** | English only |

### Limitations

- **Closed knowledge:** The chatbot can only answer what is in the dataset.
- **Word-based matching:** TF-IDF compares words, not meaning. Synonyms (e.g., "cost" and "price") are not understood unless both appear in the data.
- **No conversation memory:** Each question is processed independently; follow-up questions like "and what about that?" will not work.
- **Spelling sensitivity:** Misspelled words reduce similarity scores.
- **Threshold trade-off:** A fixed threshold may sometimes cause a wrong match or an unnecessary fallback.
- **Single-user, local use:** Not designed for many simultaneous users.
- **Not generative:** The system cannot rephrase, summarize or create new answers.

---

## 20. Future Enhancements

These are **possible future improvements**, none of which are part of the current scope:

| Enhancement | Description |
|-------------|-------------|
| Top-N suggestions | Show the 2–3 closest FAQs when confidence is low |
| Synonym handling | Add a small synonym list or use WordNet to improve matching |
| Spelling correction | Correct simple typos before matching |
| FAQ management page | Add, edit or upload FAQs from within the app |
| Feedback buttons | "Was this helpful?" to collect improvement data |
| Chat history persistence | Save conversations across sessions |
| Categories | Use the `category` column to filter or group FAQs |
| Multilingual support | Support additional languages |
| Online deployment | Host the app (for example, Streamlit Community Cloud) |
| Automated evaluation | A script to measure accuracy automatically across a test set |
| Semantic matching | Explore embedding-based similarity as a later research step |

---

## 21. Development Phases

> Durations are **suggested estimates (Placeholder)** and should be adjusted to the actual internship schedule.

| Phase | Name | Key Activities | Output | Suggested Duration |
|-------|------|----------------|--------|--------------------|
| **1** | Planning and Requirements | Define scope, choose FAQ topic, write PRD | PRD.md | Days 1–2 |
| **2** | Environment Setup | Install Python, create virtual environment, install libraries, download NLTK data | Working environment, `requirements.txt` | Day 2 |
| **3** | Dataset Preparation | Write and clean the FAQ CSV | `data/faqs.csv` | Days 2–3 |
| **4** | NLP Engine Development | Implement preprocessing, TF-IDF, cosine similarity, threshold logic | `chatbot.py` | Days 3–5 |
| **5** | Interface Development | Build the Streamlit chat UI and connect it to the NLP engine | `app.py` | Days 5–6 |
| **6** | Testing and Tuning | Run test cases, tune threshold, fix bugs, handle edge cases | Test results | Days 6–7 |
| **7** | Documentation and Delivery | Finalize README, comments, test notes; prepare demo | Final repository | Day 8 |

```mermaid
gantt
    title FAQz Development Plan (Suggested)
    dateFormat  YYYY-MM-DD
    axisFormat  Day %d
    section Planning
    Requirements and PRD        :a1, 2026-01-01, 2d
    section Setup
    Environment setup           :a2, after a1, 1d
    section Data
    Dataset preparation         :a3, after a2, 2d
    section Development
    NLP engine                  :a4, after a3, 3d
    Streamlit interface         :a5, after a4, 2d
    section Quality
    Testing and tuning          :a6, after a5, 2d
    Documentation and delivery  :a7, after a6, 1d
```

> The Gantt dates are illustrative placeholders only.

---

## 22. Project Deliverables

| # | Deliverable | Description | Status |
|---|-------------|-------------|--------|
| 1 | **Source code** | `app.py`, `chatbot.py`, `preprocessing.py`, and `config.py` | Implemented |
| 2 | **FAQ dataset** | `data/faqs.csv` with 52 question–answer pairs across 9 categories | Implemented |
| 3 | **Dependency file** | `requirements.txt` | Implemented |
| 4 | **README.md** | Setup, usage, NLP pipeline, and verified test results | Updated |
| 5 | **PRD.md** | This requirements document | Updated |
| 6 | **Test suite** | `tests/test_chatbot.py` (36 tests + threshold evaluation benchmark) | Verified (`36 passed in 11.48s`) |
| 7 | **Working demo** | Local run of `streamlit run app.py` | Verified (`/_stcore/health` `200 ok`) |
| 8 | **Internship submission** | Repository link or files as required by CodeAlpha | Ready *(Placeholder)* |

---

## Author Information

| Field | Details |
|-------|---------|
| **Name** | `<Your Full Name>` *(Placeholder)* |
| **Role** | Intern, CodeAlpha *(Placeholder)* |
| **Email** | `<your.email@example.com>` *(Placeholder)* |
| **GitHub** | `<https://github.com/your-username>` *(Placeholder)* |
| **LinkedIn** | `<https://linkedin.com/in/your-profile>` *(Placeholder)* |

---

*End of Document*
