
import json
from pathlib import Path

DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "documents.json"
)


def search_documents(query: str) -> list:
    """Search documents using keywords."""

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        documents = json.load(file)

    query_words = query.lower().split()
    results = []

    for document in documents:
        searchable_text = (
            document["title"] + " " + document["content"]
        ).lower()

        if any(word in searchable_text for word in query_words):
            results.append(document)

    return results
