from collections import Counter

import pytest

from src.analyzer import (
    analyze_document,
    count_lines,
    get_top_words,
    read_document,
    tokenize,
)


class TestReadDocument:
    def test_read_document_happy_path(self, tmp_path):
        test_file = tmp_path / "test_sample.txt"
        test_file.write_text("AI helps engineers.\nEngineers build AI.")
        assert read_document(test_file) == "AI helps engineers.\nEngineers build AI."

    def test_read_document_empty(self, tmp_path):
        test_file = tmp_path / "test_sample_empty.txt"
        test_file.write_text("")
        assert read_document(test_file) == ""

    def test_read_document_missing_file(self, tmp_path):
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


class TestGetTopWords:
    def test_get_top_words_happy_path(self):
        dic = {"ai": 2, "engineers": 2, "helps": 1, "build": 1}
        freq = Counter(dic)
        assert get_top_words(freq, k=3) == {"ai": 2, "engineers": 2, "helps": 1}

    def test_get_top_words_k_greater_than_unique_words(self):
        dic = {"ai": 2, "engineers": 2}
        freq = Counter(dic)
        assert get_top_words(freq, k=5) == {"ai": 2, "engineers": 2}

    def test_get_top_words_k_zero(self):
        dic = {"ai": 2, "engineers": 2}
        freq = Counter(dic)
        assert get_top_words(freq, k=0) == {}

    def test_get_top_words_k_negative(self):
        dic = {"ai": 2, "engineers": 2}
        freq = Counter(dic)
        with pytest.raises(ValueError):
            get_top_words(freq, k=-1)


class TestCountLines:
    def test_count_lines_happy_path(self):
        text = "Line 1\nLine 2\nLine 3"
        assert count_lines(text) == 3

    def test_count_lines_empty_string(self):
        text = ""
        assert count_lines(text) == 0

    def test_count_lines_trailing_newline(self):
        text = "Line 1\nLine 2\n"
        assert count_lines(text) == 2


class TestAnalyzeDocument:
    def test_analyze_document_happy_path(self):
        text = "AI helps engineers.\nEngineers build AI."
        analysis_output = analyze_document(text)
        assert analysis_output["total_lines"] == 2
        assert analysis_output["total_words"] == 6
        assert analysis_output["unique_words"] == 4
        assert analysis_output["top_words"] == {
            "ai": 2,
            "engineers": 2,
            "helps": 1,
            "build": 1,
        }

    def test_analyze_document_empty_string(self):
        text = ""
        analysis_output = analyze_document(text)
        assert analysis_output["total_lines"] == 0
        assert analysis_output["total_words"] == 0
        assert analysis_output["unique_words"] == 0
        assert analysis_output["top_words"] == {}
