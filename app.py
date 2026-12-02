"""Streamlit web interface for FAQz – AI-Powered FAQ Chatbot."""

import logging
from typing import Optional

import streamlit as st

import config
from chatbot import ChatResponse, DatasetError, FAQChatbot
from preprocessing import PreprocessingError

logger = logging.getLogger(__name__)

# Minimum similarity for showing "possibly related" suggestions on fallback
MIN_SUGGESTION_SCORE = 0.15


@st.cache_resource(show_spinner="Loading FAQ knowledge base and NLP model...")
def load_chatbot() -> FAQChatbot:
    """Initialize and cache the FAQChatbot instance."""
    return FAQChatbot(
        dataset_path=config.DATA_PATH,
        similarity_threshold=config.SIMILARITY_THRESHOLD,
        fallback_message=config.FALLBACK_MESSAGE,
        max_input_length=config.MAX_INPUT_LENGTH,
        ngram_range=config.NGRAM_RANGE,
        sublinear_tf=config.SUBLINEAR_TF,
        char_weight=config.CHAR_SIMILARITY_WEIGHT,
    )


def init_session_state() -> None:
    """Initialize Streamlit session state for chat history."""
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": config.WELCOME_MESSAGE,
                "meta": None,
            }
        ]


def reset_conversation() -> None:
    """Clear chat history and restore the welcome message."""
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": config.WELCOME_MESSAGE,
            "meta": None,
        }
    ]


def format_assistant_message(response: ChatResponse) -> dict:
    """Convert a ChatResponse into a UI message dictionary."""
    meta = {
        "matched_question": response.matched_question,
        "score": response.score,
        "is_fallback": response.is_fallback,
        "category": response.category,
        "suggestions": response.suggestions,
    }
    return {
        "role": "assistant",
        "content": response.answer,
        "meta": meta,
    }


def _render_match_metadata(meta: Optional[dict]) -> None:
    """Render transparent match details or related suggestions below a reply."""
    if not meta:
        return

    if not meta.get("is_fallback") and meta.get("matched_question"):
        category = meta.get("category")
        cat_text = f" · Category: {category}" if category else ""
        st.caption(
            f"Matched FAQ: *{meta['matched_question']}* "
            f"(Text similarity: {meta['score']:.2f}{cat_text})"
        )
    elif meta.get("is_fallback") and meta.get("suggestions"):
        related = [
            q for q, s in meta["suggestions"] if s >= MIN_SUGGESTION_SCORE
        ]
        if related:
            st.caption("Possibly related FAQs (not exact matches):")
            for q in related:
                st.caption(f"• {q}")


def render_message(message: dict) -> None:
    """Render a single chat message with optional match metadata."""
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        _render_match_metadata(message.get("meta"))


def handle_user_query(chatbot: FAQChatbot, query: str) -> None:
    """Process a user query and append both user and assistant messages."""
    if not query or not query.strip():
        st.warning(config.EMPTY_INPUT_MESSAGE)
        return

    cleaned_query = query.strip()
    st.session_state.messages.append(
        {"role": "user", "content": cleaned_query, "meta": None}
    )
    with st.chat_message("user"):
        st.markdown(cleaned_query)

    with st.chat_message("assistant"):
        with st.spinner("Finding the best answer..."):
            try:
                response = chatbot.get_response(cleaned_query)
                assistant_msg = format_assistant_message(response)
            except Exception as exc:
                logger.exception("Unexpected error while generating response: %s", exc)
                assistant_msg = {
                    "role": "assistant",
                    "content": (
                        "Something went wrong while processing your question. "
                        "Please try again."
                    ),
                    "meta": None,
                }

        st.markdown(assistant_msg["content"])
        _render_match_metadata(assistant_msg.get("meta"))

    st.session_state.messages.append(assistant_msg)


def render_sidebar(chatbot: Optional[FAQChatbot]) -> Optional[str]:
    """Render sidebar controls and return a selected sample question if clicked."""
    selected_sample: Optional[str] = None

    with st.sidebar:
        st.header("About FAQz")
        st.write(
            "FAQz is a retrieval-based FAQ chatbot built with Python, "
            "NLTK, Scikit-learn (TF-IDF + Cosine Similarity), Pandas, and Streamlit."
        )

        if chatbot is not None:
            num_categories = chatbot.df["category"].dropna().nunique()
            st.caption(
                f"Knowledge base: **{len(chatbot.df)}** FAQs across "
                f"**{num_categories}** categories · "
                f"Threshold: **{chatbot.similarity_threshold:.2f}**"
            )

        st.divider()
        st.subheader("Try a Sample Question")
        for idx, sample in enumerate(config.SAMPLE_QUESTIONS):
            if st.button(sample, key=f"sample_{idx}", use_container_width=True):
                selected_sample = sample

        st.divider()
        if st.button("Clear Conversation", type="secondary", use_container_width=True):
            reset_conversation()
            st.rerun()

    return selected_sample


def main() -> None:
    """Run the FAQz Streamlit application."""
    st.set_page_config(
        page_title=config.APP_TITLE,
        page_icon="🤖",
        layout="centered",
    )

    st.title(f"🤖 {config.APP_TITLE}")
    st.markdown(config.APP_SUBTITLE)

    init_session_state()

    chatbot: Optional[FAQChatbot] = None
    try:
        chatbot = load_chatbot()
    except (DatasetError, PreprocessingError) as exc:
        logger.error("Initialization failed: %s", exc)
        render_sidebar(None)
        st.error(f"Unable to start FAQz: {exc}")
        st.stop()
    except Exception as exc:
        logger.exception("Unexpected startup error: %s", exc)
        render_sidebar(None)
        st.error(
            "An unexpected error occurred while starting the chatbot. "
            "Please check the console logs for details."
        )
        st.stop()

    selected_sample = render_sidebar(chatbot)

    for message in st.session_state.messages:
        render_message(message)

    user_input = st.chat_input("Ask a question...")

    if selected_sample:
        handle_user_query(chatbot, selected_sample)
    elif user_input is not None:
        handle_user_query(chatbot, user_input)


if __name__ == "__main__":
    main()
