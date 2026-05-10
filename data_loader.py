import csv

def load_news_dataset(file_path: str) -> list[dict]:
    """
    Load news articles from a CSV file.
    Required columns:
    ID, Title, Content, Category
    Optional columns:
    Date, URL
    """
    articles = []
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            articles.append(row)
    return articles