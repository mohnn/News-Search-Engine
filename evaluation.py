from search_engine import search_articles

def precision(retrieved_ids: set[str], relevant_ids: set[str]) -> float:
    if not retrieved_ids:
        return 0.0
    return len(retrieved_ids & relevant_ids) / len(retrieved_ids)

def recall(retrieved_ids: set[str], relevant_ids: set[str]) -> float:
    if not relevant_ids:
        return 0.0
    return len(retrieved_ids & relevant_ids) / len(relevant_ids)

def f1_score(p: float, r: float) -> float:
    if p + r == 0:
        return 0.0
    return 2 * p * r / (p + r)

def evaluate_system(test_queries: dict, articles: list[dict], inverted_index: dict, top_k: int = 10) -> list[dict]:
    """
    test_queries format:
    {
        "artificial intelligence": ["1", "4", "5", "13"],
        "football match": ["2", "14"]
    }
    """
    evaluation_results = []

    for query, relevant_ids_list in test_queries.items():
        results = search_articles(query, articles, inverted_index, top_k=top_k)
        retrieved_ids = {str(result["ID"]) for result in results}
        relevant_ids = {str(doc_id) for doc_id in relevant_ids_list}

        p = precision(retrieved_ids, relevant_ids)
        r = recall(retrieved_ids, relevant_ids)
        f1 = f1_score(p, r)

        evaluation_results.append({
            "Query": query,
            "Retrieved Results": len(retrieved_ids),
            "Relevant Retrieved": len(retrieved_ids & relevant_ids),
            "Total Relevant": len(relevant_ids),
            "Precision": round(p, 2),
            "Recall": round(r, 2),
            "F1 Score": round(f1, 2)
        })

    return evaluation_results

def print_evaluation_table(results: list[dict]) -> None:
    print("\nEvaluation Results")
    print("-" * 95)
    print(f"{'Query':30} | {'Retrieved':9} | {'Relevant':8} | {'Total Rel.':10} | {'P':5} | {'R':5} | {'F1':5}")
    print("-" * 95)

    for row in results:
        print(
            f"{row['Query'][:30]:30} | "
            f"{row['Retrieved Results']:^9} | "
            f"{row['Relevant Retrieved']:^8} | "
            f"{row['Total Relevant']:^10} | "
            f"{row['Precision']:^5} | "
            f"{row['Recall']:^5} | "
            f"{row['F1 Score']:^5}"
        )
    print("-" * 95)
    
    # Macro-average summary
    if results:
        avg_precision = sum(r["Precision"] for r in results) / len(results)
        avg_recall = sum(r["Recall"] for r in results) / len(results)
        avg_f1 = sum(r["F1 Score"] for r in results) / len(results)
        
        print("\nMACRO-AVERAGE METRICS")
        print("-" * 95)
        print(f"Total Queries: {len(results)}")
        print(f"Average Precision: {avg_precision:.2f}")
        print(f"Average Recall: {avg_recall:.2f}")
        print(f"Average F1-Score: {avg_f1:.2f}")
        print("-" * 95)