
import json
import re
from pathlib import Path

KB_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"

STOPWORDS = {
    "the", "is", "a", "an", "my", "me", "it", "to", "in",
    "on", "for", "of", "and", "i", "when", "try", "this"
}


def search_knowledge_base(query: str, top_k: int = 3):
    """Retrieve the most relevant support articles using keyword matching."""
    with open(KB_PATH, encoding="utf-8") as file:
        articles = json.load(file)

    query_words = set(re.findall(r"\w+", query.lower())) - STOPWORDS
    results = []

    for article in articles:
        document_words = set(
            re.findall(
                r"\w+",
                (article["title"] + " " + " ".join(article["keywords"]) +
                 " " + article["content"]).lower()
            )
        )

        matched = query_words & document_words
        score = len(matched) / max(len(query_words), 1)

        if score > 0:
            results.append({
                "id": article["id"],
                "title": article["title"],
                "content": article["content"],
                "score": round(score, 2)
            })

    return sorted(results, key=lambda x: x["score"], reverse=True)[:top_k]


def check_solution_relevance(results: list):
    """Check whether retrieval returned sufficiently relevant articles."""
    relevant = [item for item in results if item["score"] >= 0.25]
    return {
        "is_relevant": bool(relevant),
        "articles": relevant
    }
