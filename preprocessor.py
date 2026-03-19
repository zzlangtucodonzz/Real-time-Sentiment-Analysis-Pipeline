"""
preprocessor.py - Phase 2: Data Preprocessing
Cleans raw news text before feeding it to the FinBERT sentiment model.
"""

import re
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """Clean raw news text by removing URLs, HTML, emojis, and extra whitespace.

    Args:
        text: The raw, unprocessed text string from a news article.

    Returns:
        A cleaned string ready for FinBERT inference.
    """
    try:
        # Step 1: Remove URLs (http, https, www)
        text = re.sub(r"https?://\S+|www\.\S+", "", text)

        # Step 2: Remove HTML tags (e.g. <a href='...'>, <br>, <p>)
        text = re.sub(r"<[^>]+>", "", text)

        # Step 3: Remove special characters & emojis
        # Keep only: letters, digits, spaces, and financial punctuation .,!?$%'"-
        text = re.sub(r"[^a-zA-Z0-9\s.,!?$%'\"\-]", "", text)

        # Step 4: Collapse multiple spaces into one & strip edges
        text = re.sub(r"\s+", " ", text).strip()

        return text

    except Exception as exc:
        logger.error("Text cleaning failed: %s", exc)
        return text
