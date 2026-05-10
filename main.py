from data_loader import load_news_dataset
from indexer import build_dictionary, build_inverted_index
from search_engine import search_articles
from evaluation import evaluate_system, print_evaluation_table

DATASET_PATH = "news.csv"

def print_article(result: dict) -> None:
    print(f"Title   : {result['Title']}")
    print(f"Category: {result['Category']}")
    print(f"Date    : {result['Date']}")
    print(f"Score   : {result['Score']}")
    print(f"URL     : {result['URL']}")
    print(f"Snippet : {result['Content'][:180]}...")
    print("-" * 70)

def run_search_mode(articles, inverted_index):
    print("\nNews Search Engine")
    print("Type your search query. Type 'exit' to stop.")
    print("-" * 70)

    while True:
        query = input("\nEnter your search query: ").strip()

        if query.lower() == "exit":
            print("Goodbye!")
            break

        if not query:
            print("Please enter a valid query.")
            continue

        results = search_articles(query, articles, inverted_index, top_k=10)

        if not results:
            print("No results found.")
            continue

        print(f"\nTop {len(results)} results for: {query}")
        print("-" * 70)

        for result in results:
            print_article(result)

def run_evaluation_mode(articles, inverted_index):
    test_queries = {
        "artificial intelligence": ["1", "4", "5", "13"],
        "football match": ["2", "14"],
        "economic policy": ["3", "7", "11", "15"],
        "health vaccine": ["8", "12"],
        "cybersecurity attacks": ["9"]
    }

    results = evaluate_system(test_queries, articles, inverted_index, top_k=10)
    print_evaluation_table(results)

def main():
    articles = load_news_dataset(DATASET_PATH)

    dictionary = build_dictionary(articles)
    inverted_index = build_inverted_index(articles)

    print("=" * 70)
    print("NEWS SEARCH ENGINE USING INFORMATION RETRIEVAL")
    print("=" * 70)
    print(f"Number of articles     : {len(articles)}")
    print(f"Dictionary size        : {len(dictionary)} unique terms")
    print(f"Inverted index entries : {len(inverted_index)} terms")
    print("=" * 70)

    while True:
        print("\nChoose an option:")
        print("1. Search news articles")
        print("2. Run evaluation")
        print("3. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            run_search_mode(articles, inverted_index)
        elif choice == "2":
            run_evaluation_mode(articles, inverted_index)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    main()