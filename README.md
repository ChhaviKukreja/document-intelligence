
# Document Intelligence

A lightweight Python application for analysing UTF-8 plain-text documents and extracting textual statistics through a command-line interface and a reusable Python analysis engine.

## Objective

Build a modular, reliable and extensible document analysis tool while applying software engineering principles, efficient data structures, automated testing and application integration.

## Features

- UTF-8 text document reading and validation.
- Text normalisation and tokenisation using regular expressions.
- Total line count, word count and unique word count.
- Top five most frequent words.
- Efficient frequency counting using `collections.Counter`.
- Human-readable and JSON output formats.
- Reusable analysis engine independent of the CLI.
- Configurable top-k frequency selection through a helper function.
- Exception handling for invalid paths and document-reading errors.
- Automated unit and CLI integration testing using pytest.
- Code linting and formatting using Ruff.

## Project Structure

```text
document-intelligence/
├── data/
│   └── sample.txt
├── docs/
│   └── skill-design.md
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

Python 3.12 is the development and testing environment.

Clone the repository and navigate to the project directory.

Create and activate a virtual environment on Linux or WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

The application uses Python's standard library and does not require external runtime dependencies.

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

Use the optional `--json` flag to generate machine-readable output.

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

Export results to a JSON file:

```bash
python main.py data/sample.txt --json > analysis.json
```

### Help

```bash
python main.py --help
```

### Programmatic Usage

The analysis engine can be imported directly into another Python application.

```python
from src.analyzer import analyze_document

text = "AI helps engineers.\nEngineers build AI."
result = analyze_document(text)

print(result)
```

To analyse a local document programmatically:

```python
from pathlib import Path
from src.analyzer import read_document, analyze_document

text = read_document(Path("data/sample.txt"))
result = analyze_document(text)

print(result)
```

The analysis engine returns a Python dictionary without requiring command-line arguments or printing results.

## Architecture

The application separates document processing from input handling and presentation.

```mermaid
flowchart TD
    A[CLI User] --> B[main.py]
    C[External Python Application] --> D[Analysis Engine]
    B --> D
    D --> E[Structured Statistics]
```

The shared analysis engine can be reused by future interfaces such as REST APIs and AI agent tools.

### Core Components

| Component | Responsibility |
|---|---|
| `read_document()` | Read UTF-8 file content |
| `tokenize()` | Normalise text and extract lowercase tokens |
| `count_lines()` | Calculate the number of lines |
| `get_top_words()` | Retrieve the k most frequent words from a Counter |
| `analyze_document()` | Generate structured document statistics |
| `main()` | Handle CLI arguments, file validation and output formatting |

### Processing Pipeline

1. Obtain document content.
2. Calculate the number of lines.
3. Normalise and tokenise the text.
4. Build a word-frequency counter.
5. Calculate total and unique word counts.
6. Extract the five most frequent words.
7. Return structured statistics.
8. Present results in the requested format.

A single `Counter` instance is reused for unique word counting and frequent word selection, avoiding redundant frequency calculations.

## JSON Output Structure

| Field | Data Type | Description |
|---|---|---|
| `total_lines` | Integer | Number of lines |
| `total_words` | Integer | Total number of tokens |
| `unique_words` | Integer | Number of distinct tokens |
| `top_words` | Object | Up to five frequent words and their counts |

All four fields are present in successful responses, including empty documents.

Words with equal frequencies are selected according to their first occurrence in the document. Consumers should not rely on JSON object ordering to determine rankings.

## Error Handling

The application handles:

- Missing required command-line arguments.
- Invalid or non-existent file paths.
- Directory paths supplied instead of files.
- File-reading errors.
- Unicode decoding errors.
- Negative values of `k` in `get_top_words()`.

Empty documents are valid inputs and produce zero-valued statistics.

### CLI Exit Codes

| Exit Code | Meaning |
|---|---|
| `0` | Successful execution or help output |
| `1` | File validation, document-reading or runtime failure |
| `2` | Command-line argument parsing failure |

Successful CLI results are written to standard output, while handled errors are written to standard error.

### Top-K Edge Cases

| Scenario | Behaviour |
|---|---|
| Empty frequency counter | Returns an empty dictionary |
| `k = 0` | Returns an empty dictionary |
| `k < 0` | Raises `ValueError` |
| Fewer than k unique words | Returns all available words |

The `get_top_words()` helper supports configurable values of `k`. The current CLI and `analyze_document()` function use a fixed value of five.

## Automated Testing

The project contains 30 automated test cases, including 24 unit test cases and six CLI integration tests.

### Unit Tests

Located in `tests/test_analyzer.py`.

| Function | Test Coverage |
|---|---|
| `read_document()` | Valid file, empty file, missing file |
| `tokenize()` | Basic text, empty input, punctuation, whitespace, case normalisation, numbers and underscores |
| `get_top_words()` | Top-k selection, zero k, negative k, fewer than k unique words |
| `count_lines()` | Multiline text, empty text, trailing newline |
| `analyze_document()` | Complete document statistics and empty input |

### CLI Integration Tests

Located in `tests/test_cli.py`.

The tests execute the application as a separate Python process using `subprocess.run()`.

| Test Scenario | Expected Behaviour |
|---|---|
| Default output | Correct human-readable statistics |
| JSON output | Valid JSON containing accurate statistics |
| JSON flag before file path | Successful argument parsing |
| Empty document | Zero counts and empty frequency dictionary |
| Missing file | Error message and exit code `1` |
| Missing required argument | Argument parsing error and exit code `2` |

The tests use pytest's `tmp_path` fixture for isolated temporary documents and `sys.executable` to use the current Python interpreter.

### Running Tests

Execute all commands from the project root.

Run the complete test suite:

```bash
python -m pytest
```

Run tests with detailed output:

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

Check linting:

```bash
ruff check .
```

Check formatting:

```bash
ruff format --check .
```

Apply formatting:

```bash
ruff format .
```

## Technologies Used

- Python
- argparse
- pathlib
- collections.Counter
- Regular expressions
- JSON
- subprocess
- pytest
- Ruff
- Git and GitHub

## Current Limitations

- Supports UTF-8 plain-text documents only.
- Loads the entire document into memory.
- The CLI and analysis engine return a maximum of five frequent words.
- Contractions may be split into separate tokens.
- Multilingual tokenisation and Unicode normalisation require improvements.
- JSON object ordering does not guarantee portable ranking.
- Error messages are not structured for machine-readable consumption.
- Some filesystem validation errors may produce an unhandled traceback.
- CLI integration tests assume execution from the project root.
- Does not perform semantic or contextual text analysis.

## Future Improvements

### Application Interfaces

- Expose document analysis through a REST API using FastAPI.
- Introduce request and response validation.
- Add API integration tests.
- Package the application as an AI agent skill.
- Explore MCP-based integration.

### Document Processing

- Configurable analysis parameters.
- Stop-word filtering.
- Improved contraction handling.
- Unicode normalisation and multilingual tokenisation.
- Reading time estimation.
- Vocabulary diversity analysis.
- PDF and DOCX support.

### Software Engineering

- Formal JSON output schema.
- Structured error responses.
- Improved test coverage and portability.
- Streaming document processing.
- Runtime and memory benchmarking.

## Agent Integration

The proposed agent workflow, supported interfaces, output contract and acceptance criteria are documented in [docs/skill-design.md](docs/skill-design.md).