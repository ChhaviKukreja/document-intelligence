import argparse
import json
import sys
from pathlib import Path

from src.analyzer import analyze_document, read_document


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
            text = read_document(args.file_path)
        except (OSError, UnicodeError) as e:
            sys.exit(f"Error reading the document: {e}")
    else:
        sys.exit("Invalid/missing filepath. Try again")

    analysis_output = analyze_document(text)

    # Display the results
    if args.json:
        print(json.dumps(analysis_output, indent=4))
    else:
        print("Document analysis")
        print("---------------------------------")
        print(f"Total line count in the document : {analysis_output['total_lines']}")
        print(f"Total word count in the document : {analysis_output['total_words']}")
        print(
            f"Total count of unique words in the document : {analysis_output['unique_words']} \n"
        )
        print("Most frequent words: \n")
        for word, count in analysis_output["top_words"].items():
            print(f"{word} : {count}")


if __name__ == "__main__":
    main()
