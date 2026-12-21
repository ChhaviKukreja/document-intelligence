import re
from collections import Counter
from pathlib import Path


def read_document(file_path: Path) -> str:
    """Read a UTF-8 text document.

    Args:
        file_path (Path): Path to the text document.

    Returns:
        str: Document content

    Raises:
        FileNotFoundError: If the specified file does not exist.
        PermissionError: If the file cannot be accessed.
        IsADirectoryError: If the path points to a directory.
        UnicodeDecodeError: If the file contains invalid UTF-8 data.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
    return content


def tokenize(text: str) -> list[str]:
    """Normalize and tokenize text into lowercase words.

    Replaces punctuation and other non-word, non-whitespace
    characters with spaces while preserving alphanumeric
    characters and underscores.

    Args:
        text (str): Raw document content.

    Returns:
        list[str]: Lowercase tokens in their original order.
    """
    clean = re.sub(r"[^\w\s]", " ", text)
    return clean.lower().split()


def get_top_words(freq: Counter[str], k: int = 5) -> dict[str, int]:
    """Return the k most frequent words and their frequencies.

    Args:
        freq (Counter[str]): Frequency counter of words.
        k (int): Maximum number of words to return. Defaults to 5.

    Returns:
        dict[str, int]: Words and their frequencies in descending
            order of frequency. Returns all available words if
            fewer than k unique words exist.

    Raises:
        ValueError: If k is negative.
    """
    if k < 0:
        raise ValueError("k must be a non-negative integer.")
    return dict(freq.most_common(k))


def count_lines(text: str) -> int:
    """Count the number of lines in the given text.

    Args:
        text (str): Raw document content.

    Returns:
        int: Total number of lines. Returns 0 for empty text.
            A trailing newline does not create an additional line.
    """
    return len(text.splitlines())


def analyze_document(text: str) -> dict:
    """Analyze document content and generate structured statistics.

    Tokenizes the text, calculates word frequencies, and determines
    the five most frequent words.

    Args:
        text (str): Raw document content.

    Returns:
        dict: Document statistics containing:
            - total_lines (int): Total number of lines.
            - total_words (int): Total number of words.
            - unique_words (int): Number of distinct words.
            - top_words (dict[str, int]): Five most frequent words
              and their corresponding frequencies.
    """
    total_lines = count_lines(text)
    words = tokenize(text)
    freq = Counter(words)
    total_words = len(words)
    unique_words = len(freq)
    top_k_words = get_top_words(freq, k=5)

    analysis_output = {
        "total_lines": total_lines,
        "total_words": total_words,
        "unique_words": unique_words,
        "top_words": top_k_words,
    }

    return analysis_output
