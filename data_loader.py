import csv

CLASS_MAP = {
    "1": "World",
    "2": "Sports",
    "3": "Business",
    "4": "Technology"
}

def load_news_dataset(file_path: str) -> list[dict]:
    """
    Load news articles from a CSV file.
    Supports two formats:
    1. Old format: ID, Title, Content, Category, Date, URL (with header)
    2. New format (AG News): Class, Title, Description (no header, 3 columns)
    
    Generates ID and maps Class to Category if needed.
    """
    articles = []
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        
        # Peek at first row to detect format
        first_row = next(reader, None)
        if not first_row:
            return articles
        
        # Check if it's new format (Class, Title, Description) or old format
        # New format: first column is numeric (Class: 1-4), exactly 3 columns
        is_new_format = (len(first_row) == 3 and 
                        first_row[0].strip().isdigit())
        
        if is_new_format:
            # Process first row as data
            article = _transform_ag_news_list(first_row, 1)
            articles.append(article)
            
            # Process remaining rows
            for idx, row in enumerate(reader, start=2):
                if len(row) >= 3:
                    article = _transform_ag_news_list(row, idx)
                    articles.append(article)
        else:
            # Old format with header - rewind and use DictReader
            file.seek(0)
            reader_dict = csv.DictReader(file)
            for idx, row in enumerate(reader_dict, start=1):
                if "ID" not in row or not row["ID"]:
                    row["ID"] = str(idx)
                articles.append(row)
    
    return articles


def _transform_ag_news_list(row_list: list, doc_id: int) -> dict:
    """
    Transform AG News format (list-based) to system format.
    row_list: [Class, Title, Description]
    """
    class_id = row_list[0].strip() if len(row_list) > 0 else "4"
    title = row_list[1].strip() if len(row_list) > 1 else ""
    description = row_list[2].strip() if len(row_list) > 2 else ""
    
    return {
        "ID": str(doc_id),
        "Title": title,
        "Content": description,
        "Category": CLASS_MAP.get(class_id, "Technology"),
        "Date": "",
        "URL": ""
    }