# Document Intelligence

A lightweight Python command-line tool for analysing text documents and extracting textual statistics in human-readable and machine-readable formats.

## Objective

Build a modular, reliable and extensible document analysis tool while applying software engineering principles, efficient data structures, automated testing and command-line interface development.

## Features

- Command-line interface using `argparse`.
- UTF-8 text document reading and validation.
- Text normalisation and tokenisation using regular expressions.
- Total line count.
- Total word count.
- Unique word count.
- Top five most frequent words.
- Efficient frequency counting using `collections.Counter`.
- Human-readable and JSON output formats.
- Exception handling for invalid file paths and document-reading errors.
- Automated unit and CLI integration testing using pytest.
- Code linting and formatting using Ruff.

## Project Structure

```text
document-intelligence/
├── data/
│   └── sample.txt
├── src/
│   ├── __init__.py
│   └── analyzer.py
├── tests/
│   ├── test_analyzer.py
│   └── test_cli.py
├── main.py
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on Linux or WSL:

```bash
source .venv/bin/activate
```

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

The application itself uses Python's standard library and does not require external runtime dependencies.

## Usage

### Standard Output

```bash
python main.py data/sample.txt
```

Example output:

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

### JSON Output

Use the optional `--json` flag to generate structured, machine-readable output.

```bash
python main.py data/sample.txt --json
```

Example output:

```json
{
    "total_lines": 2,
    "total_words": 6,
    "unique_words": 4,
    "top_words": {
        "ai": 2,
        "engineers": 2,
        "helps": 1,
        "build": 1
    }
}
```

The flag can also be specified before the file path:

```bash
python main.py --json data/sample.txt
```

JSON output can be redirected to a file for further processing or integration with external applications:

```bash
python main.py data/sample.txt --json > analysis.json
```

### Help

```bash
python main.py --help
```

## JSON Output Structure

| Field | Data type | Description |
|---|---|---|
| `total_lines` | Integer | Number of lines in the document |
| `total_words` | Integer | Total number of tokens |
| `unique_words` | Integer | Number of distinct tokens |
| `top_words` | Object | Up to five most frequent words and their frequencies |

All four fields are present in successful JSON responses, including those generated for empty documents.

Words with equal frequencies are selected according to their first occurrence in the document. Consumers should not rely on JSON object key ordering to determine word rankings.

## Implementation

The application follows the following processing pipeline:

1. Parse command-line arguments.
2. Validate the input file.
3. Read the document and calculate its line count.
4. Normalise and tokenise the document.
5. Build a word-frequency dictionary.
6. Calculate document statistics.
7. Display results in the requested output format.

Frequency counting is performed using `collections.Counter`. The same frequency dictionary is reused to calculate the unique word count and retrieve the five most frequent words, avoiding redundant computation.

## Error Handling

The application handles:

- Missing required command-line arguments.
- Invalid or non-existent file paths.
- Directory paths supplied instead of files.
- File-reading errors.
- Unicode decoding errors.

Empty documents are treated as valid inputs and produce zero-valued statistics.

### Exit Codes

| Exit code | Meaning |
|---|---|
| `0` | Successful execution |
| `1` | File validation or document-reading failure |
| `2` | Command-line argument parsing failure |

Successful results are written to standard output, while handled error messages are written to standard error.

## Automated Testing

The project includes both unit tests and CLI integration tests.

### Unit Tests

Located in `tests/test_analyzer.py`.

The unit tests validate individual document-processing functions, including:

- Reading valid documents.
- Reading empty documents.
- Handling non-existent files.
- Text normalisation.
- Tokenisation.
- Punctuation handling.
- Whitespace handling.
- Empty input handling.

### CLI Integration Tests

Located in `tests/test_cli.py`.

Integration tests execute the application as a separate Python process using `subprocess.run()`.

The test suite verifies:

| Test scenario | Expected behaviour |
|---|---|
| Default output | Correct human-readable statistics |
| JSON output | Valid JSON containing accurate statistics |
| JSON flag before file path | Successful execution regardless of argument order |
| Empty document | Zero counts and an empty frequency dictionary |
| Missing file | Appropriate error message and exit code `1` |
| Missing required argument | Argument parsing error and exit code `2` |

The integration tests use pytest's `tmp_path` fixture to create isolated temporary documents and `sys.executable` to execute the application using the current Python interpreter.

### Running Tests

Run all commands from the project root.

Execute the complete test suite:

```bash
python -m pytest
```

Execute tests with detailed output:

```bash
python -m pytest -v
```

Run only unit tests:

```bash
python -m pytest tests/test_analyzer.py
```

Run only CLI integration tests:

```bash
python -m pytest tests/test_cli.py
```

## Code Quality

Check for linting violations:

```bash
ruff check .
```

Check code formatting:

```bash
ruff format --check .
```

Apply code formatting:

```bash
ruff format .
```

## Technologies Used

- Python
- argparse
- collections.Counter
- pathlib
- Regular expressions
- JSON
- subprocess
- pytest
- Ruff
- Git and GitHub

## Current Limitations

- Supports UTF-8 plain-text documents only.
- Loads the entire document into memory.
- Displays a maximum of five frequent words.
- Contractions may be split into separate tokens.
- Multilingual tokenisation and Unicode normalisation require further improvements.
- JSON object ordering does not provide portable ranking guarantees.
- Error messages are not yet structured for machine-readable consumption.
- CLI integration tests currently assume execution from the project root.
- Does not perform semantic or contextual text analysis.

## Future Improvements

### Document Processing

- Improved contraction and apostrophe handling.
- Unicode normalisation and multilingual tokenisation.
- Stop-word filtering.
- Reading time estimation.
- Vocabulary diversity analysis.
- Configurable number of most frequent words.

### Software Engineering

- Separation of document analysis from CLI presentation.
- Reusable document analysis interface.
- Improved filesystem exception handling.
- Expanded automated test coverage.
- Test parametrization and portability.
- Streaming document processing for large files.
- Runtime and memory benchmarking.

### Application Integration

- Formal JSON output schema.
- Ordered representation of word rankings.
- Structured error responses.
- Support for PDF and Word documents.
- Integration with external applications and AI agents.
- Advanced natural language processing capabilities.