
# Document Intelligence

A lightweight Python application for analysing plain-text documents and extracting structured textual statistics through a command-line interface, a reusable Python analysis engine and a REST API.

## Objective

Build a modular, reliable and extensible document analysis application while applying software engineering principles, efficient data structures, automated testing, API development and AI agent integration.

## Features

- UTF-8 text document reading and validation.
- Regular expression-based text normalisation and tokenisation.
- Total line count, word count and unique word count.
- Top five most frequent words.
- Efficient frequency counting using `collections.Counter`.
- Human-readable and JSON CLI output.
- Reusable analysis engine independent of application interfaces.
- REST API implemented using FastAPI.
- Request validation using Pydantic.
- Interactive API documentation through Swagger UI.
- Configurable top-k frequency selection through a helper function.
- Exception handling for document-reading errors.
- Automated unit, CLI integration and API integration tests.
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
│   ├── analyzer.py
│   └── api.py
├── tests/
│   ├── test_analyzer.py
│   ├── test_cli.py
│   └── test_api.py
├── main.py
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Regular expressions | Text normalisation and tokenisation |
| collections.Counter | Word frequency calculation |
| argparse | Command-line argument parsing |
| FastAPI | REST API development |
| Pydantic | Request validation |
| Uvicorn | ASGI application server |
| HTTPX2 | HTTP client for API testing |
| pytest | Automated testing |
| Ruff | Code linting and formatting |

## Installation

Python 3.12 is the development and testing environment.

Clone the repository and navigate to the project root.

Create and activate a virtual environment on Linux or WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Runtime Dependencies

Install dependencies required to run the REST API:

```bash
python -m pip install -r requirements.txt
```

The core analysis engine and CLI use Python's standard library and can operate independently of the REST API dependencies.

### Development Dependencies

Install runtime and development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

The development requirements include the runtime requirements, testing dependencies and code quality tools.

## Usage

### 1. Command-Line Interface

Analyse a local text document:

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

Example response:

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

Display available command-line arguments:

```bash
python main.py --help
```

### 2. Programmatic Usage

The analysis engine can be imported directly into another Python application.

```python
from src.analyzer import analyze_document

text = "AI helps engineers.\nEngineers build AI."
result = analyze_document(text)

print(result)
```

Analyse a local document programmatically:

```python
from pathlib import Path
from src.analyzer import analyze_document, read_document

text = read_document(Path("data/sample.txt"))
result = analyze_document(text)

print(result)
```

The analysis engine returns a Python dictionary independently of command-line argument parsing, HTTP request handling and output formatting.

### 3. REST API

Start the development server from the project root:

```bash
python -m uvicorn src.api:app --reload
```

The application is available at:

```text
http://127.0.0.1:8000
```

The `--reload` flag is intended for local development.

### Interactive API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

OpenAPI specification:

```text
http://127.0.0.1:8000/openapi.json
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check application availability |
| POST | `/analyze` | Analyse raw document text |

### Health Check

```bash
curl http://127.0.0.1:8000/health
```

Response:

```json
{
    "status": "ok"
}
```

HTTP status: `200 OK`

### Analyse Document

```bash
curl -X POST http://127.0.0.1:8000/analyze \
    -H "Content-Type: application/json" \
    -d '{"text": "AI helps engineers. Engineers build AI."}'
```

Request body:

```json
{
    "text": "AI helps engineers. Engineers build AI."
}
```

Response:

```json
{
    "total_lines": 1,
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

HTTP status: `200 OK`

### Request Schema

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | String | Yes | Raw document content |

The API validates incoming requests using a Pydantic model.

Empty strings are accepted as valid inputs.

The API accepts document content rather than local file paths. It does not currently support direct file uploads.

### Invalid Requests

Example request with a missing required field:

```json
{}
```

Example validation response:

```json
{
    "detail": [
        {
            "type": "missing",
            "loc": ["body", "text"],
            "msg": "Field required",
            "input": {}
        }
    ]
}
```

HTTP status: `422 Unprocessable Content`

The exact validation response may vary across FastAPI and Pydantic versions.

### HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 404 | Requested endpoint does not exist |
| 405 | HTTP method not allowed |
| 422 | Request validation failed |
| 500 | Unexpected internal server error |

## Architecture

The application separates input handling, document analysis and output presentation.

```mermaid
flowchart TD
    A[CLI User] --> B[main.py]
    C[HTTP Client] --> D[src/api.py]
    E[Python Application] --> F[Shared Analysis Engine]
    B --> G[Read Local Document]
    G --> F
    D --> H[Pydantic Request Validation]
    H --> F
    F --> I[Structured Statistics]
    I --> J[CLI Output]
    I --> K[HTTP JSON Response]
    I --> L[Python Dictionary]
```

All supported interfaces reuse the same analysis engine, ensuring consistent statistical computation and avoiding duplicated business logic.

### Core Components

| Component | Responsibility |
|---|---|
| `read_document()` | Read UTF-8 file content |
| `tokenize()` | Normalise text and extract lowercase tokens |
| `count_lines()` | Calculate the number of lines |
| `get_top_words()` | Retrieve the k most frequent words |
| `analyze_document()` | Generate structured document statistics |
| `main()` | Handle CLI arguments, file validation and output |
| `DocumentText` | Validate incoming API requests |
| `healthcheck()` | Report API availability |
| `analyze_document_api()` | Handle HTTP document analysis requests |

### Processing Pipeline

1. Obtain document content through the CLI, Python interface or REST API.
2. Calculate the number of lines.
3. Replace punctuation and non-word characters with spaces.
4. Convert text to lowercase.
5. Extract individual tokens.
6. Build a word-frequency counter.
7. Calculate total and unique word counts.
8. Retrieve the five most frequent words.
9. Return structured statistics.
10. Present results through the selected interface.

A single `Counter` instance is reused for unique word counting and frequent word selection.

## Output Contract

| Field | Data Type | Description |
|---|---|---|
| `total_lines` | Integer | Total number of lines |
| `total_words` | Integer | Total number of tokens |
| `unique_words` | Integer | Total number of distinct tokens |
| `top_words` | Dictionary | Up to five frequent words mapped to their counts |

The CLI JSON output, Python interface and REST API share the same statistical output structure.

### Analysis Behaviour

- Tokenisation is case-insensitive through lowercase conversion.
- Punctuation is replaced with spaces.
- Alphanumeric characters and underscores are preserved.
- Whitespace separates tokens.
- Empty documents return zero counts.
- Whitespace-only documents may contain lines but no words.
- A trailing newline does not create an additional line.
- Fewer than five unique words result in all available words being returned.
- Equal-frequency words are selected according to their first occurrence in the input.

Consumers should not rely on JSON object key ordering to determine word rankings.

### Empty Document Response

```json
{
    "total_lines": 0,
    "total_words": 0,
    "unique_words": 0,
    "top_words": {}
}
```

## Complexity Analysis

Let:

- N represent the number of characters in the document.
- W represent the total number of tokens.
- U represent the number of unique tokens.
- K represent the requested number of frequent words.

| Operation | Time Complexity | Additional Space Complexity |
|---|---|---|
| Document reading | O(N) | O(N) |
| Line counting | O(N) | O(N) |
| Tokenisation | O(N) | O(N) |
| Frequency counting | O(N + W), expected | O(U) entries |
| Total word count | O(1) | O(1) |
| Unique word count | O(1) | O(1) |
| Top-k selection | O(U log K) | O(K) |
| Complete analysis | O(N), expected | O(N) |

The top-k complexity assumes 1 < K < U. For K greater than or equal to U, selection may require sorting all unique words.

The application uses a fixed K of five, making frequent word selection linear in the number of unique tokens.

The frequency counter retains unique word strings, whose combined character length also contributes to memory consumption.

### Performance Considerations

Although the analysis algorithm has linear expected time complexity, the implementation performs multiple text traversals and creates intermediate data structures.

Potential memory bottlenecks include:

- Loading the complete document into memory.
- Creating a temporary list of lines.
- Creating normalised and lowercase strings.
- Materialising all tokens in a list.
- Maintaining a frequency counter for unique tokens.

Large-document processing may require significantly more memory than the original document size.

Streaming and lazy tokenisation are planned improvements.

## Error Handling

### CLI

| Exit Code | Meaning |
|---|---|
| 0 | Successful execution |
| 1 | File validation, reading or runtime failure |
| 2 | Invalid command-line arguments |

The CLI handles common file-reading failures, including invalid paths, inaccessible documents and invalid UTF-8 content.

### Python Interface

Document-reading functions may raise filesystem and decoding exceptions.

The `get_top_words()` helper raises `ValueError` for negative values of k.

### REST API

FastAPI and Pydantic handle request validation.

Requests with missing, null or incorrectly typed text fields return HTTP 422.

Unexpected application failures may result in HTTP 500 responses.

## Automated Testing

The project includes three levels of automated testing.

### Unit Tests

Location:

```text
tests/test_analyzer.py
```

These tests verify individual analysis functions, including document reading, tokenisation, line counting, frequency selection and complete document analysis.

### CLI Integration Tests

Location:

```text
tests/test_cli.py
```

CLI integration tests use Python's `subprocess` module to execute the application and verify its output, exit codes and argument handling.

### API Integration Tests

Location:

```text
tests/test_api.py
```

API integration tests use FastAPI's `TestClient` to exercise HTTP endpoints without manually starting the Uvicorn server.

The testing strategy covers:

- Health endpoint availability.
- Successful document analysis.
- Empty and multiline document handling.
- Invalid request payloads.
- Missing and incorrectly typed fields.
- HTTP response status codes.
- Structured JSON response validation.

### Run All Tests

```bash
python -m pytest -v
```

### Run Individual Test Suites

```bash
python -m pytest tests/test_analyzer.py -v
python -m pytest tests/test_cli.py -v
python -m pytest tests/test_api.py -v
```

### Inspect Test Collection

```bash
python -m pytest --collect-only -q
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

Verify installed dependency compatibility:

```bash
python -m pip check
```

## Current Limitations

- Supports plain-text documents only.
- Loads the complete document into memory.
- Performs multiple text-processing passes.
- Materialises all tokens before frequency calculation.
- Contractions may be split into separate tokens.
- Limited multilingual tokenisation and Unicode normalisation.
- Analysis returns a maximum of five frequent words.
- Analysis parameters are not configurable through the CLI or API.
- API response structure is not enforced by a dedicated response model.
- Unexpected API request fields are ignored by default.
- No explicit API request-size limit.
- No authentication, rate limiting or production deployment configuration.
- Synchronous analysis may block the asynchronous API event loop.
- Some filesystem validation errors may produce an unhandled traceback.
- Does not perform semantic analysis or contextual interpretation.

## Future Improvements

### Performance and Scalability

- Generator-based tokenisation.
- Streaming and chunk-based document processing.
- Reduced intermediate memory allocations.
- Runtime and memory benchmarking.
- Improved API concurrency handling.
- Request-size validation.

### Application Interfaces

- Explicit Pydantic response models.
- Configurable analysis parameters.
- Consistent handling of unexpected request fields.
- Structured application-level error responses.
- Improved API documentation.

### Document Processing

- Stop-word filtering.
- Improved contraction handling.
- Unicode normalisation.
- Multilingual tokenisation.
- Reading time estimation.
- Vocabulary diversity analysis.
- PDF and DOCX support.

### AI Agent Integration

- Package the application as a reusable agent skill.
- Create operational SKILL.md instructions.
- Test the skill with compatible AI agents.
- Explore MCP-based tool integration.

## Agent Integration

The proposed agent workflow, supported interfaces, output contract, security considerations and acceptance criteria are documented in:

[docs/skill-design.md](docs/skill-design.md)

The CLI, Python interface and REST API are implemented. Agent skill packaging and agent-specific integration testing remain future milestones.