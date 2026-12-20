import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from src.analyzer import read_document, tokenize


def main():
    """Parse command-line arguments and display document statistics.

    Validates the input file, processes its content, and displays
    line count, word count, unique word count, and the five most
    frequent words in either human-readable or JSON format.

    Raises:
        SystemExit: If argument parsing, file validation,
            or document reading fails.
    """
    # Accept command-line arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("file_path", type=Path, help="Write the file path here")
    parser.add_argument(
        "--json", action="store_true", help="Display document statistics in JSON format"
    )
    args = parser.parse_args()

    # Read the document
    if args.file_path.is_file():
        try:
            text, total_lines = read_document(args.file_path)
        except (OSError, UnicodeError) as e:
            sys.exit(f"Error reading the document: {e}")
    else:
        sys.exit("Invalid/missing filepath. Try again")
    words = tokenize(text)
    freq = Counter(words)
    total_words = len(words)
    unique_words = len(freq)
    top_5_words = freq.most_common(5)

    # Display the results
    if args.json:
        json_dict = {
            "total_lines": total_lines,
            "total_words": total_words,
            "unique_words": unique_words,
            "top_words": dict(top_5_words),
        }
        print(json.dumps(json_dict, indent=4))
    else:
        print("Document analysis")
        print("---------------------------------")
        print(f"Total line count in the document : {total_lines}")
        print(f"Total word count in the document : {total_words}")
        print(f"Total count of unique words in the document : {unique_words} \n")
        print("Most frequent words: \n")
        for k, v in top_5_words:
            print(f"{k} : {v}")


if __name__ == "__main__":
    main()
