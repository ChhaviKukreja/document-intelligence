# Document Intelligence

## Objective

A command-line application for processing and analysing text documents using Python. The project aims to provide basic document insights while following modular software design, automated testing and clean coding practices.

## Features

- Document ingestion from local text files.
- Text normalisation through lowercase conversion and punctuation handling.
- Word frequency analysis.
- Document statistics:
  - Total line count.
  - Total word count.
  - Unique word count.
  - Five most frequently occurring words.
- File path validation and graceful error handling.
- UTF-8 text decoding.
- Automated unit testing using pytest.

## Tech Stack

- **Python 3.12** — Core application development.
- **argparse** — Command-line argument parsing.
- **pathlib** — File path management.
- **re** — Regular expression-based text processing.
- **collections.Counter** — Word frequency analysis.
- **pytest** — Automated unit testing.
- **Ruff** — Code linting and formatting.

## Project Structure

```text
document-intelligence/
├── src/
│   ├── __init__.py
│   └── analyzer.py
├── tests/
│   └── test_analyzer.py
├── data/
├── reports/
├── main.py
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Installation

### Prerequisites

- Python 3.12 or compatible version.
- Git (if cloning the repository).

### Environment Setup

Navigate to the project directory:

```bash
cd document-intelligence
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on Linux or WSL:

```bash
source .venv/bin/activate
```

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

The core application uses Python's standard library and does not require external runtime dependencies.

## Usage

Run the application by providing the path to a text document:

```bash
python main.py <file_path>
```

### Example

```bash
python main.py data/sample.txt
```

Sample input:

```text
AI helps engineers.
Engineers build AI.
```

Expected output:

```text
Document analysis
---------------------------------
Total line count in the document : 2
Total word count in the document : 6
Total count of unique words in the document : 4

Most frequent words:

ai : 2
engineers : 2
helps : 1
build : 1
```

To view available command-line arguments:

```bash
python main.py --help
```

## Testing

The project uses pytest to verify document ingestion and tokenisation behaviour.

Run all unit tests:

```bash
python -m pytest
```

Run tests with detailed output:

```bash
python -m pytest -v
```

The test suite covers:

- Successful document reading.
- Empty documents.
- Missing files.
- Empty and whitespace-only strings.
- Punctuation handling.
- Case normalisation.
- Multiple whitespace characters.
- Numbers and underscores.

## Code Quality

Ruff is used to maintain consistent code quality and formatting.

Check for linting issues:

```bash
ruff check .
```

Check code formatting:

```bash
ruff format --check .
```

## Current Limitations

- Supports only plain-text documents.
- Processes one document at a time.
- Loads the entire document into memory, which may be inefficient for large files.
- Uses basic regular expression-based tokenisation.
- Does not currently preserve contractions and apostrophes correctly.
- Does not perform stop-word removal or semantic analysis.
- Displays results only through the command-line interface.
- Does not currently support exporting analysis results.

## Future Improvements

- Support additional document formats such as PDF and DOCX.
- Improve tokenisation and Unicode punctuation handling.
- Introduce stop-word removal, stemming and lemmatisation.
- Support configurable word-frequency limits.
- Implement batch processing of multiple documents.
- Export analysis results in JSON and CSV formats.
- Introduce memory-efficient processing for large documents.
- Expand automated test coverage.
- Implement continuous integration using GitHub Actions.
- Introduce keyword extraction using TF-IDF.
- Develop document similarity and semantic search capabilities.

## Project Status

Under active development. The current version focuses on establishing a reliable foundation for document processing, testing and software engineering practices.