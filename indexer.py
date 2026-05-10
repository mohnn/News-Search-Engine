from collections import defaultdict
from preprocessing import preprocess

def build_dictionary(articles: list[dict]) -> set[str]:
    """
    Build a dictionary containing all unique important words in the corpus.
    """
    dictionary = set()
    for article in articles:
        text = article.get("Title", "") + " " + article.get("Content", "")
        words = preprocess(text)
        dictionary.update(words)
    return dictionary

def build_inverted_index(articles: list[dict]) -> dict:
    """
    Build an inverted index:
    word -> {doc_id: frequency}

    Example:
    {
        "ai": {"1": 2, "4": 1},
        "football": {"2": 3}
    }
    """
    inverted_index = defaultdict(dict)

    for article in articles:
        doc_id = str(article["ID"])
        text = article.get("Title", "") + " " + article.get("Content", "")
        words = preprocess(text)

        for word in words:
            if doc_id not in inverted_index[word]:
                inverted_index[word][doc_id] = 0
            inverted_index[word][doc_id] += 1

    return dict(inverted_index)