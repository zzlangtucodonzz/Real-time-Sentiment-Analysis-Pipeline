"""
fetcher.py - Phase 1: Data Ingestion
Fetches financial news articles from NewsAPI.
(Simplified version - Reddit source removed for MVP)
"""

import os
import logging

import requests
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
load_dotenv()

NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")
NEWSAPI_ENDPOINT = "https://newsapi.org/v2/everything"
REQUEST_TIMEOUT_SECONDS = 10

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def get_financial_news(limit: int = 50) -> list[dict]:
    """Fetch financial news articles from NewsAPI.

    Args:
        limit: Maximum number of articles to retrieve (default 50).

    Returns:
        A list of dicts, each containing 'title', 'source', and 'url'.
    """

    if not NEWSAPI_KEY:
        logger.error("NEWSAPI_KEY is missing. Please check your .env file.")
        return []

    params = {
        "q": "finance OR stock OR investing OR market",
        "apiKey": NEWSAPI_KEY,
        "pageSize": limit,
        "language": "en",
        "sortBy": "publishedAt",
    }

    try:
        logger.info("Requesting %d articles from NewsAPI...", limit)
        response = requests.get(
            NEWSAPI_ENDPOINT, params=params, timeout=REQUEST_TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.RequestException as exc:
        logger.error("Failed to connect to NewsAPI: %s", exc)
        return []

    raw_articles = data.get("articles", [])
    logger.info("Received %d raw articles from NewsAPI.", len(raw_articles))

    # --- Data Filtering & Normalization ---
    cleaned_articles: list[dict] = []
    for article in raw_articles:
        title = article.get("title")
        if not title or title == "[Removed]":
            continue

        source_name = article.get("source", {}).get("name", "Unknown")

        cleaned_articles.append(
            {
                "title": title,
                "source": f"NewsAPI - {source_name}",
                "url": article.get("url", ""),
            }
        )

    logger.info(
        "Kept %d articles after filtering (removed %d invalid entries).",
        len(cleaned_articles),
        len(raw_articles) - len(cleaned_articles),
    )

    return cleaned_articles
