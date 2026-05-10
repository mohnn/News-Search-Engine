import re

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "am", "be", "been", "being",
    "and", "or", "but", "if", "then", "to", "of", "in", "on", "for", "from",
    "by", "with", "as", "at", "this", "that", "these", "those", "it", "its",
    "into", "after", "before", "during", "about", "can", "may", "will", "would",
    "should", "could", "has", "have", "had", "do", "does", "did", "their",
    "they", "them", "he", "she", "his", "her", "we", "our", "you", "your"
}

def simple_stem(word: str) -> str:
    """
    Simple stemming function for educational use.
    It removes common English suffixes.
    """
    suffixes = ["ingly", "edly", "ing", "ed", "ies", "s"]
    for suffix in suffixes:
        if word.endswith(suffix) and len(word) > len(suffix) + 2:
            if suffix == "ies":
                return word[:-3] + "y"
            return word[:-len(suffix)]
    return word

def normalize_text(text: str) -> str:
    """
    Text Normalization:
    - convert to lowercase
    - remove URLs
    - remove numbers and punctuation
    - remove extra spaces
    """
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def tokenize(text: str) -> list[str]:
    """
    Tokenization:
    Split text into separate words.
    """
    return text.split()

def preprocess(text: str) -> list[str]:
    """
    Full preprocessing pipeline:
    1. Normalization
    2. Tokenization
    3. Stop word removal
    4. Stemming
    """
    normalized = normalize_text(text)
    tokens = tokenize(normalized)
    tokens = [word for word in tokens if word not in STOP_WORDS]
    tokens = [simple_stem(word) for word in tokens]
    return tokens