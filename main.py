import argparse
import sys
from collections import Counter
from pathlib import Path

from src.analyzer import read_document, tokenize


def main():
    """Parse command-line arguments and display document statistics.

    Validates the input file, processes its content, and displays
    line count, word count, unique word count, and the five most
    frequent words.

    Raises:
        SystemExit: If argument parsing, file validation,
            or document reading fails.
    """
    # Accept command-line arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("file_path", type=Path, help="Write the file path here")
    args = parser.parse_args()

    # Read the document
    if args.file_path.is_file():
        try:
            text, total_lines = read_document(args.file_path)
        except Exception as e:
            sys.exit(f"Error reading the document: {e}")
    else:
        sys.exit("Invalid/missing filepath. Try again")
    words = tokenize(text)
    total_words = len(words)
    unique_words = len(set(words))

    # Display the results
    print("Document analysis")
    print("---------------------------------")
    print(f"Total line count in the document : {total_lines}")
    print(f"Total word count in the document : {total_words}")
    print(f"Total count of unique words in the document : {unique_words} \n")
    print("Most frequent words: \n")
    top5 = Counter(words).most_common(5)
    for k, v in top5:
        print(f"{k} : {v}")


if __name__ == "__main__":
    main()
