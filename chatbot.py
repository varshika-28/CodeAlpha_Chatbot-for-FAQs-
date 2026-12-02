"""Core retrieval-based FAQ chatbot engine using TF-IDF and cosine similarity."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple, Union

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import config
from preprocessing import normalize_basic, preprocess_text


class DatasetError(Exception):
    """Raised when the FAQ dataset is missing, malformed, or empty."""


@dataclass(frozen=True)
class ChatResponse:
    """Structured response returned by FAQChatbot.get_response."""

    answer: str
    matched_question: Optional[str]
    score: float
    is_fallback: bool
    category: Optional[str] = None
    error_message: Optional[str] = None
    suggestions: List[Tuple[str, float]] = field(default_factory=list)


def load_faq_dataset(filepath: Union[str, Path] = config.DATA_PATH) -> pd.DataFrame:
    """Load and validate the FAQ dataset from a CSV file."""
    path = Path(filepath)
    if not path.exists() or not path.is_file():
        raise DatasetError(
            f"FAQ dataset file not found at '{path}'. "
            "Please ensure the CSV file exists."
        )

    try:
        df = pd.read_csv(path, encoding="utf-8")
    except pd.errors.EmptyDataError as exc:
        raise DatasetError("The FAQ dataset file is empty.") from exc
    except Exception as exc:
        raise DatasetError(f"Failed to read FAQ dataset: {exc}") from exc

    if df.empty:
        raise DatasetError("The FAQ dataset contains no rows.")

    missing_cols = [col for col in config.REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise DatasetError(
            f"FAQ dataset is missing required column(s): {', '.join(missing_cols)}."
        )

    # Clean whitespace and drop rows with missing or empty questions/answers
    cleaned_df = df.copy()
    cleaned_df["question"] = cleaned_df["question"].astype("string").str.strip()
    cleaned_df["answer"] = cleaned_df["answer"].astype("string").str.strip()

    valid_mask = (
        cleaned_df["question"].notna()
        & cleaned_df["answer"].notna()
        & (cleaned_df["question"] != "")
        & (cleaned_df["answer"] != "")
    )
    cleaned_df = cleaned_df.loc[valid_mask].reset_index(drop=True)

    if cleaned_df.empty:
        raise DatasetError(
            "No valid FAQ entries remain after removing rows with missing "
            "or empty questions/answers."
        )

    if "category" not in cleaned_df.columns:
        cleaned_df["category"] = None
    else:
        cleaned_df["category"] = cleaned_df["category"].astype("string").str.strip()

    return cleaned_df


class FAQChatbot:
    """Retrieval-based FAQ chatbot powered by word + character TF-IDF and cosine similarity."""

    def __init__(
        self,
        dataset_path: Union[str, Path] = config.DATA_PATH,
        similarity_threshold: float = config.SIMILARITY_THRESHOLD,
        fallback_message: str = config.FALLBACK_MESSAGE,
        max_input_length: int = config.MAX_INPUT_LENGTH,
        ngram_range: Tuple[int, int] = config.NGRAM_RANGE,
        sublinear_tf: bool = config.SUBLINEAR_TF,
        char_weight: float = config.CHAR_SIMILARITY_WEIGHT,
    ) -> None:
        if not 0.0 <= similarity_threshold <= 1.0:
            raise ValueError("similarity_threshold must be between 0.0 and 1.0.")
        if not 0.0 <= char_weight <= 1.0:
            raise ValueError("char_weight must be between 0.0 and 1.0.")

        self.dataset_path = Path(dataset_path)
        self.similarity_threshold = similarity_threshold
        self.fallback_message = fallback_message
        self.max_input_length = max_input_length
        self.char_weight = char_weight

        self.df = load_faq_dataset(self.dataset_path)
        self.df["processed_question"] = self.df["question"].apply(preprocess_text)
        self.df["char_question"] = self.df["question"].apply(normalize_basic)

        # Keep only FAQs that retain at least one token after preprocessing
        non_empty_mask = self.df["processed_question"].str.strip() != ""
        self.df = self.df.loc[non_empty_mask].reset_index(drop=True)
        if self.df.empty:
            raise DatasetError(
                "All FAQ questions became empty after preprocessing. "
                "Please provide more descriptive FAQ questions."
            )

        self.word_vectorizer = TfidfVectorizer(
            ngram_range=ngram_range,
            sublinear_tf=sublinear_tf,
        )
        self.faq_word_matrix = self.word_vectorizer.fit_transform(
            self.df["processed_question"]
        )

        self.char_vectorizer = TfidfVectorizer(
            analyzer="char_wb",
            ngram_range=config.CHAR_NGRAM_RANGE,
            sublinear_tf=sublinear_tf,
        )
        self.faq_char_matrix = self.char_vectorizer.fit_transform(
            self.df["char_question"]
        )

    def get_response(self, user_query: str) -> ChatResponse:
        """Find the best matching FAQ answer for a user question."""
        if not isinstance(user_query, str) or not user_query.strip():
            return ChatResponse(
                answer=config.EMPTY_INPUT_MESSAGE,
                matched_question=None,
                score=0.0,
                is_fallback=True,
                error_message=config.EMPTY_INPUT_MESSAGE,
            )

        trimmed_query = user_query.strip()
        if len(trimmed_query) > self.max_input_length:
            return ChatResponse(
                answer=config.TOO_LONG_INPUT_MESSAGE,
                matched_question=None,
                score=0.0,
                is_fallback=True,
                error_message=config.TOO_LONG_INPUT_MESSAGE,
            )

        processed_query = preprocess_text(trimmed_query)
        char_query = normalize_basic(trimmed_query)
        if not processed_query:
            return ChatResponse(
                answer=self.fallback_message,
                matched_question=None,
                score=0.0,
                is_fallback=True,
            )

        word_vector = self.word_vectorizer.transform([processed_query])
        word_scores = (
            cosine_similarity(word_vector, self.faq_word_matrix).flatten()
            if word_vector.nnz > 0
            else np.zeros(len(self.df), dtype=float)
        )

        if self.char_weight > 0.0 and char_query:
            char_vector = self.char_vectorizer.transform([char_query])
            char_scores = (
                cosine_similarity(char_vector, self.faq_char_matrix).flatten()
                if char_vector.nnz > 0
                else np.zeros(len(self.df), dtype=float)
            )
            blended_scores = (
                (1.0 - self.char_weight) * word_scores + self.char_weight * char_scores
            )
            # Promote strong character-level matches to handle minor spelling typos
            strong_char_mask = char_scores >= config.CHAR_ONLY_MIN_SCORE
            scores = np.where(
                strong_char_mask,
                np.maximum(blended_scores, char_scores),
                blended_scores,
            )
        else:
            char_scores = np.zeros(len(self.df), dtype=float)
            scores = word_scores

        # Deterministic tie-breaking: np.argmax selects the first occurrence
        best_idx = int(np.argmax(scores))
        best_score = float(scores[best_idx])
        best_word_score = float(word_scores[best_idx])
        best_char_score = float(char_scores[best_idx])

        # Collect top related suggestions for optional display
        top_indices = np.argsort(scores, kind="stable")[::-1][: config.TOP_SUGGESTIONS]
        suggestions = [
            (str(self.df.loc[i, "question"]), float(scores[i]))
            for i in top_indices
            if scores[i] > 0.0
        ]

        # Guard against pure character-ngram noise on out-of-vocabulary queries
        has_valid_signal = (
            best_word_score > 0.0 or best_char_score >= config.CHAR_ONLY_MIN_SCORE
        )
        if not has_valid_signal or best_score < self.similarity_threshold:
            return ChatResponse(
                answer=self.fallback_message,
                matched_question=None,
                score=best_score,
                is_fallback=True,
                suggestions=suggestions,
            )

        best_row = self.df.loc[best_idx]
        category = (
            str(best_row["category"])
            if pd.notna(best_row["category"]) and str(best_row["category"]).strip()
            else None
        )

        return ChatResponse(
            answer=str(best_row["answer"]),
            matched_question=str(best_row["question"]),
            score=best_score,
            is_fallback=False,
            category=category,
            suggestions=suggestions,
        )
