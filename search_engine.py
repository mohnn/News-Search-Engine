from collections import defaultdict
from preprocessing import preprocess

def search_articles(query: str, articles: list[dict], inverted_index: dict, top_k: int = 10) -> list[dict]:
    """
    Search for relevant news articles using the inverted index.
    Ranking method:
    - Each matched query word increases the document score.
    - Higher frequency means higher score.
    """
    query_words = preprocess(query)
    scores = defaultdict(int)

    for word in query_words:
        if word in inverted_index:
            for doc_id, frequency in inverted_index[word].items():
                scores[doc_id] += frequency

    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)

    id_to_article = {str(article["ID"]): article for article in articles}
    results = []

    for doc_id, score in ranked[:top_k]:
        article = id_to_article[doc_id]
        results.append({
            "ID": article.get("ID", ""),
            "Title": article.get("Title", ""),
            "Category": article.get("Category", ""),
            "Date": article.get("Date", ""),
            "URL": article.get("URL", ""),
            "Content": article.get("Content", ""),
            "Score": score
        })

    return results