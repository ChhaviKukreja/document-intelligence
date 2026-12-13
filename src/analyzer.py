import re
from pathlib import Path


def read_document(file_path: Path) -> tuple[str, int]:
    """Read a UTF-8 text document and count its lines.

    Args:
        file_path (Path): Path to the text document.

    Returns:
        tuple[str, int]: Document content and total line count.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        PermissionError: If the file cannot be accessed.
        IsADirectoryError: If the path points to a directory.
        UnicodeDecodeError: If the file contains invalid UTF-8 data.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        total_lines = len(content.splitlines())
    return content, total_lines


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
