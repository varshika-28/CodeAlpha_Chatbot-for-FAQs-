"""NLP text preprocessing utilities using NLTK."""

from functools import lru_cache
import re
from typing import Set

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

REQUIRED_NLTK_RESOURCES = (
    ("tokenizers/punkt", "punkt"),
    ("tokenizers/punkt_tab", "punkt_tab"),
    ("corpora/stopwords", "stopwords"),
    ("corpora/wordnet", "wordnet"),
)

# Preserve negation words so queries like "promo code not working" retain meaning
NEGATION_WORDS = frozenset({"no", "not", "nor", "never"})

# Lightweight contraction expansion before punctuation removal
CONTRACTION_PATTERNS = (
    (re.compile(r"\bwon't\b"), "will not"),
    (re.compile(r"\bcan't\b"), "can not"),
    (re.compile(r"n't\b"), " not"),
    (re.compile(r"'re\b"), " are"),
    (re.compile(r"'ve\b"), " have"),
    (re.compile(r"'ll\b"), " will"),
    (re.compile(r"'m\b"), " am"),
    (re.compile(r"'s\b"), ""),
)


class PreprocessingError(Exception):
    """Raised when required NLP resources cannot be loaded."""


def ensure_nltk_resources() -> None:
    """Verify required NLTK datasets exist, downloading missing ones once."""
    for resource_path, download_name in REQUIRED_NLTK_RESOURCES:
        try:
            nltk.data.find(resource_path)
        except LookupError:
            try:
                downloaded = nltk.download(download_name, quiet=True)
                if not downloaded:
                    raise PreprocessingError(
                        f"Failed to download required NLTK resource '{download_name}'."
                    )
            except PreprocessingError:
                raise
            except Exception as exc:
                raise PreprocessingError(
                    f"Unable to load or download NLTK resource '{download_name}'. "
                    "Please check your internet connection or run: "
                    "python -c \"import nltk; nltk.download('punkt'); "
                    "nltk.download('punkt_tab'); nltk.download('stopwords'); "
                    "nltk.download('wordnet')\""
                ) from exc


@lru_cache(maxsize=1)
def _get_stop_words() -> Set[str]:
    """Load and cache English stop words while preserving negations."""
    ensure_nltk_resources()
    return set(stopwords.words("english")) - NEGATION_WORDS


@lru_cache(maxsize=1)
def _get_lemmatizer() -> WordNetLemmatizer:
    """Create and cache a WordNet lemmatizer instance."""
    ensure_nltk_resources()
    return WordNetLemmatizer()


def normalize_basic(text: str) -> str:
    """Apply basic lowercasing, contraction normalization, and symbol cleaning."""
    if not isinstance(text, str):
        return ""

    cleaned = text.strip().lower()
    if not cleaned:
        return ""

    for pattern, replacement in CONTRACTION_PATTERNS:
        cleaned = pattern.sub(replacement, cleaned)

    cleaned = re.sub(r"[^a-z0-9\s]", " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def preprocess_text(text: str) -> str:
    """Clean and normalize input text for word-level TF-IDF vectorization.

    Steps:
    1. Validate non-empty string input.
    2. Lowercase, expand common contractions, and remove punctuation/symbols.
    3. Tokenize with NLTK word_tokenize.
    4. Remove English stop words (keeping negations) and 1-char noise.
    5. Lemmatize nouns and verbs to their base form.
    """
    cleaned = normalize_basic(text)
    if not cleaned:
        return ""

    ensure_nltk_resources()
    stop_words = _get_stop_words()
    lemmatizer = _get_lemmatizer()

    tokens = word_tokenize(cleaned)
    normalized_tokens = []
    for token in tokens:
        if token in stop_words or len(token) <= 1:
            continue
        lemma = lemmatizer.lemmatize(token)
        if lemma == token:
            lemma = lemmatizer.lemmatize(token, pos="v")
        normalized_tokens.append(lemma)

    return " ".join(normalized_tokens)
