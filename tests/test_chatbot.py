"""Unit, integration, and evaluation tests for the FAQz chatbot."""

from pathlib import Path

import pytest

import config
from chatbot import DatasetError, FAQChatbot, load_faq_dataset
from preprocessing import normalize_basic, preprocess_text


@pytest.fixture(scope="module")
def bot() -> FAQChatbot:
    """Create a shared FAQChatbot instance for tests."""
    return FAQChatbot()


class TestPreprocessing:
    """Tests for NLTK text preprocessing and normalization."""

    def test_lowercase_and_punctuation_removal(self) -> None:
        result = preprocess_text("How DO I Reset My PASSWORD?!!")
        assert "password" in result
        assert "reset" in result
        assert "?" not in result
        assert "!" not in result
        assert result == result.lower()

    def test_contraction_and_negation_preservation(self) -> None:
        result = preprocess_text("My promo code isn't working!")
        tokens = result.split()
        assert "not" in tokens
        assert "promo" in tokens
        assert "code" in tokens

    def test_extra_spaces_cleaned(self) -> None:
        assert normalize_basic("   How   long   is   shipping?  ") == "how long is shipping"

    def test_stopword_removal(self) -> None:
        result = preprocess_text("What is the refund policy for this?")
        tokens = result.split()
        assert "the" not in tokens
        assert "is" not in tokens
        assert "for" not in tokens
        assert "refund" in tokens
        assert "policy" in tokens

    def test_lemmatization_nouns_and_verbs(self) -> None:
        result = preprocess_text("returning damaged items")
        assert "return" in result
        assert "item" in result

    def test_empty_and_invalid_input(self) -> None:
        assert preprocess_text("") == ""
        assert preprocess_text("   \t\n  ") == ""
        assert preprocess_text("???!!!...") == ""
        assert preprocess_text(None) == ""  # type: ignore[arg-type]


class TestDatasetLoading:
    """Tests for CSV dataset loading and validation."""

    def test_load_default_dataset(self) -> None:
        df = load_faq_dataset(config.DATA_PATH)
        assert not df.empty
        assert "question" in df.columns
        assert "answer" in df.columns
        assert 40 <= len(df) <= 60

    def test_missing_dataset_raises_error(self, tmp_path: Path) -> None:
        missing_path = tmp_path / "does_not_exist.csv"
        with pytest.raises(DatasetError, match="not found"):
            load_faq_dataset(missing_path)

    def test_empty_file_raises_error(self, tmp_path: Path) -> None:
        empty_file = tmp_path / "empty.csv"
        empty_file.write_text("", encoding="utf-8")
        with pytest.raises(DatasetError, match="empty"):
            load_faq_dataset(empty_file)

    def test_missing_columns_raises_error(self, tmp_path: Path) -> None:
        bad_csv = tmp_path / "bad.csv"
        bad_csv.write_text("prompt,reply\nhi,hello\n", encoding="utf-8")
        with pytest.raises(DatasetError, match="missing required column"):
            load_faq_dataset(bad_csv)

    def test_drops_rows_with_missing_values(self, tmp_path: Path) -> None:
        csv_file = tmp_path / "partial.csv"
        csv_file.write_text(
            "question,answer\n"
            "How do I reset my password?,Click Forgot Password.\n"
            ",Missing question\n"
            "Missing answer,\n",
            encoding="utf-8",
        )
        df = load_faq_dataset(csv_file)
        assert len(df) == 1
        assert df.loc[0, "question"] == "How do I reset my password?"


class TestChatbotMatching:
    """Tests for TF-IDF + cosine similarity matching across categories A-D."""

    # Category A: Exact matching
    @pytest.mark.parametrize(
        "query,expected_substring",
        [
            ("How do I reset my password?", "Forgot Password"),
            ("What is your refund policy?", "30 days"),
            ("Do you offer international shipping?", "50 countries"),
            ("How can I track my order?", "tracking link"),
            ("Do you offer cash on delivery?", "cash on delivery is not available"),
        ],
    )
    def test_exact_faq_questions(
        self, bot: FAQChatbot, query: str, expected_substring: str
    ) -> None:
        resp = bot.get_response(query)
        assert not resp.is_fallback
        assert resp.score >= 0.90
        assert expected_substring.lower() in resp.answer.lower()

    # Category B: Different wording
    @pytest.mark.parametrize(
        "query,expected_substring",
        [
            ("How can I get my money back for a return?", "refund"),
            ("Can I buy without making an account?", "guest"),
            ("Where do I download my receipt?", "invoice"),
            ("My coupon code isn't working at checkout", "promo code"),
            ("Do you have any physical shops I can visit?", "exclusively online"),
        ],
    )
    def test_reworded_questions(
        self, bot: FAQChatbot, query: str, expected_substring: str
    ) -> None:
        resp = bot.get_response(query)
        assert not resp.is_fallback
        assert resp.score >= bot.similarity_threshold
        assert expected_substring.lower() in resp.answer.lower()

    # Category C: Text variations (case, extra spaces, punctuation, minor typos)
    def test_uppercase_extra_spaces_and_punctuation(self, bot: FAQChatbot) -> None:
        normal = bot.get_response("Do you offer international shipping?")
        noisy = bot.get_response("  DO   YOU   OFFER  INTERNATIONAL   SHIPPING???!!!  ")
        assert not noisy.is_fallback
        assert noisy.answer == normal.answer
        assert noisy.matched_question == normal.matched_question

    @pytest.mark.parametrize(
        "typo_query,expected_substring",
        [
            ("How do I rset my pasword?", "Forgot Password"),
            ("What is your refnd polcy?", "30 days"),
            ("How can I trak my ordr?", "tracking"),
        ],
    )
    def test_minor_spelling_variations(
        self, bot: FAQChatbot, typo_query: str, expected_substring: str
    ) -> None:
        resp = bot.get_response(typo_query)
        assert not resp.is_fallback
        assert expected_substring.lower() in resp.answer.lower()

    # Category D: Unmatched questions & edge cases
    @pytest.mark.parametrize(
        "unrelated_query",
        [
            "Who won the cricket world cup match yesterday?",
            "What is the capital of France?",
            "Can you write a Python sorting algorithm for me?",
            "How is the weather in Tokyo today?",
            "asdf qwerty zxcvbn",
            "???!!!@@@",
        ],
    )
    def test_unrelated_and_noise_queries_return_fallback(
        self, bot: FAQChatbot, unrelated_query: str
    ) -> None:
        resp = bot.get_response(unrelated_query)
        assert resp.is_fallback
        assert resp.answer == config.FALLBACK_MESSAGE
        assert resp.matched_question is None

    def test_empty_input_handled_gracefully(self, bot: FAQChatbot) -> None:
        resp = bot.get_response("   ")
        assert resp.is_fallback
        assert resp.answer == config.EMPTY_INPUT_MESSAGE

    def test_very_long_input_handled_gracefully(self, bot: FAQChatbot) -> None:
        long_query = "password " * 100
        resp = bot.get_response(long_query)
        assert resp.is_fallback
        assert resp.answer == config.TOO_LONG_INPUT_MESSAGE

    def test_deterministic_behavior_and_tie_breaking(
        self, bot: FAQChatbot, tmp_path: Path
    ) -> None:
        q = "How long does standard shipping take?"
        r1 = bot.get_response(q)
        r2 = bot.get_response(q)
        assert r1 == r2

        # Tie-breaking: first matching row in dataset wins
        tie_csv = tmp_path / "tie.csv"
        tie_csv.write_text(
            "question,answer\n"
            "How do I reset password?,First answer.\n"
            "How do I reset password?,Second answer.\n",
            encoding="utf-8",
        )
        tie_bot = FAQChatbot(dataset_path=tie_csv)
        tie_resp = tie_bot.get_response("How do I reset password?")
        assert tie_resp.answer == "First answer."

    def test_invalid_parameters_raise_value_error(self) -> None:
        with pytest.raises(ValueError):
            FAQChatbot(similarity_threshold=1.5)
        with pytest.raises(ValueError):
            FAQChatbot(char_weight=-0.1)


class TestEvaluationBenchmark:
    """Category F: Measure overall matching and fallback accuracy on an evaluation set."""

    def test_evaluation_set_accuracy(self, bot: FAQChatbot) -> None:
        # (query, expected_category_or_None_for_fallback)
        eval_cases = [
            ("How do I reset my password?", "Account"),
            ("I need to change my saved delivery address", "Account"),
            ("Can I return an item for a refund?", "Returns & Refunds"),
            ("How long before the refund hits my bank?", "Returns & Refunds"),
            ("Do you ship outside the country?", "Shipping"),
            ("How much do I need to spend for free shipping?", "Shipping"),
            ("Where can I see my package tracking?", "Orders"),
            ("Can I cancel an order I just placed?", "Orders"),
            ("Which credit cards do you take?", "Payments"),
            ("How do I use a gift card at checkout?", "Payments"),
            ("What are your support hours?", "Support"),
            ("Is there a warranty on electronics?", "Warranty"),
            ("How do I get notified when an item is restocked?", "Shopping"),
            ("How do I stop receiving marketing emails?", "About"),
            ("Tell me a joke about cats", None),
            ("What is the boiling point of water?", None),
            ("Recommend a good movie to watch tonight", None),
            ("Who is the president of Brazil?", None),
        ]

        correct = 0
        for query, expected_category in eval_cases:
            resp = bot.get_response(query)
            if expected_category is None:
                if resp.is_fallback:
                    correct += 1
            else:
                if not resp.is_fallback and resp.category == expected_category:
                    correct += 1

        accuracy = correct / len(eval_cases)
        assert accuracy >= 0.85, f"Evaluation accuracy {accuracy:.2%} below 85% ({correct}/{len(eval_cases)})"
