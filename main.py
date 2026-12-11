import argparse
from pathlib import Path
from collections import Counter
import sys

from src.analyzer import read_document, tokenize, analyze_document


def main():
    #TODO (done): Accept command-line arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("file_path", type = Path, help = "Write the file path here")
    args = parser.parse_args()

    #TODO (done): Read the document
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

    #TODO (done): Analyze its contents
    word_freq = analyze_document(words)

    #TODO (done): Display the results 
    print("Document analysis")
    print("---------------------------------")
    print(f"Total line count in the document : {total_lines}")
    print(f"Total word count in the document : {total_words}")
    print(f"Total count of unique words in the document : {unique_words} \n")
    print("Most frequent words: \n")
    top5 = Counter(word_freq).most_common(5)
    for k, v in top5:
        print(f"{k} : {v}")
    

if __name__ == "__main__":
    main()