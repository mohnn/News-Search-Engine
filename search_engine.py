from collections import defaultdict
from preprocessing import preprocess
import math

def compute_idf(inverted_index: dict, total_docs: int) -> dict:
    """
    Compute IDF (Inverse Document Frequency) for each term.
    IDF(term) = log(total_docs / docs_containing_term)
    """
    idf = {}
    for term, postings in inverted_index.items():
        docs_with_term = len(postings)
        idf[term] = math.log(total_docs / docs_with_term) if docs_with_term > 0 else 0
    return idf

def search_articles(query: str, articles: list[dict], inverted_index: dict, top_k: int = 10) -> list[dict]:
    """
    Search for relevant news articles using TF-IDF ranking.
    Ranking method:
    - TF-IDF(word, doc) = TF(word, doc) * IDF(word)
    - TF is term frequency from inverted index
    - IDF is log(total_docs / docs_containing_term)
    """
    query_words = preprocess(query)
    scores = defaultdict(float)
    total_docs = len(articles)
    
    # Compute IDF for all terms
    idf = compute_idf(inverted_index, total_docs)
    
    # Calculate TF-IDF scores for each document
    for word in query_words:
        if word in inverted_index:
            word_idf = idf[word]
            for doc_id, tf in inverted_index[word].items():
                scores[doc_id] += tf * word_idf
    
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
            "Score": round(score, 4)
        })
    
    return results