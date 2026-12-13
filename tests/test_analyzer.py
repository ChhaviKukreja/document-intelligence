import pytest

from src.analyzer import read_document, tokenize


class TestAnalyzer:
    def test_read_document_happy_path(self, tmp_path):
        test_file = tmp_path / "test_sample.txt"
        test_file.write_text("AI helps engineers.\nEngineers build AI.")
        assert read_document(test_file) == (
            "AI helps engineers.\nEngineers build AI.",
            2,
        )

    def test_read_document_empty(self, tmp_path):
        test_file = tmp_path / "test_sample_empty.txt"
        test_file.write_text("")
        assert read_document(test_file) == ("", 0)

    def test_read_document_missing_file(self, tmp_path):
        # missing file or permission issue
        with pytest.raises(FileNotFoundError):
            read_document(tmp_path / "missing.txt")


class TestTokenize:
    def test_tokenize_happy_path(self):
        text = "Engineers build AI. AI helps engineers."
        assert tokenize(text) == [
            "engineers",
            "build",
            "ai",
            "ai",
            "helps",
            "engineers",
        ]

    def test_tokenize_empty_string(self):
        text = ""
        assert tokenize(text) == []

    def test_tokenize_with_punctuation(self):
        text = "Hello, world! This is a test."
        assert tokenize(text) == ["hello", "world", "this", "is", "a", "test"]

    @pytest.mark.parametrize(
        "input_text, output_text",
        [
            ("  \t\n ", []),
            ("!?,.;", []),
            ("hello,world", ["hello", "world"]),
            ("data-driven", ["data", "driven"]),
            ("AI   helps", ["ai", "helps"]),
            ("AI\nhelps\tengineers", ["ai", "helps", "engineers"]),
            ("AI Ai ai", ["ai", "ai", "ai"]),
            ("Python3 2026", ["python3", "2026"]),
            ("user_name", ["user_name"]),
        ],
    )
    def test_tokenize_various_cases(self, input_text, output_text):
        assert tokenize(input_text) == output_text
