from pathlib import Path
import re
from collections import defaultdict
import sys

def read_document (file_path: Path) -> tuple[str, int]:
    #TODO (done): Read the document, handle missing files and empty documents gracefully.
    with open(file_path, "r", encoding = 'utf-8') as file:
        content = file.read()
        total_lines = len(content.splitlines())
    return content, total_lines  


def tokenize(text: str) -> list[str]:
    #TODO (done): Convert words to lowercase and remove punctuation
    clean = re.sub(r'[^\w\s]', " ", text)
    return clean.lower().split()


def analyze_document(words: list[str]) -> defaultdict:
    word_freq = defaultdict(int)
    for word in words:
        word_freq[word] += 1
    return word_freq
    

    