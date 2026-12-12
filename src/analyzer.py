import re
from pathlib import Path

def read_document (file_path: Path) -> tuple[str, int]:
    # Read the document, handle missing files and empty documents gracefully.
    with open(file_path, "r", encoding = 'utf-8') as file:
        content = file.read()
        total_lines = len(content.splitlines())
    return content, total_lines  


def tokenize(text: str) -> list[str]:
    # Convert words to lowercase and remove punctuation
    clean = re.sub(r'[^\w\s]', " ", text)
    return clean.lower().split()

    