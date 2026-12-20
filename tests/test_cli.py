import sys
import json
import subprocess


class TestCLI:
    def test_default_output(self, tmp_path):
        test_file = tmp_path / "test_sample.txt"
        test_file.write_text("AI helps engineers.\nEngineers build AI.")
        result = subprocess.run(
            [sys.executable, "main.py", str(test_file)], capture_output=True, text=True
        )
        assert result.returncode == 0
        output = result.stdout

        assert "Document analysis" in output
        assert "Total line count in the document : 2" in output
        assert "Total word count in the document : 6" in output
        assert "Total count of unique words in the document : 4" in output

        assert "ai : 2" in output
        assert "engineers : 2" in output
        assert "helps : 1" in output
        assert "build : 1" in output
        assert result.stderr == ""

    def test_json_output(self, tmp_path):
        test_file = tmp_path / "test_sample.txt"
        test_file.write_text("AI helps engineers.\nEngineers build AI.")
        result = subprocess.run(
            [sys.executable, "main.py", str(test_file), "--json"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert result.stdout
        output = json.loads(result.stdout)
        assert output["total_lines"] == 2
        assert output["total_words"] == 6
        assert output["unique_words"] == 4
        assert output["top_words"] == {"ai": 2, "engineers": 2, "helps": 1, "build": 1}

    def test_json_flag_before_path(self, tmp_path):
        test_file = tmp_path / "test_sample.txt"
        test_file.write_text("AI helps engineers.\nEngineers build AI.")
        result = subprocess.run(
            [sys.executable, "main.py", "--json", str(test_file)],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert result.stdout
        output = json.loads(result.stdout)
        assert output["total_lines"] == 2
        assert output["total_words"] == 6
        assert output["unique_words"] == 4
        assert output["top_words"] == {"ai": 2, "engineers": 2, "helps": 1, "build": 1}

    def test_empty_document(self, tmp_path):
        test_file = tmp_path / "test_sample_empty.txt"
        test_file.write_text("")
        result = subprocess.run(
            [sys.executable, "main.py", str(test_file), "--json"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert result.stdout
        output = json.loads(result.stdout)
        assert output["total_lines"] == 0
        assert output["total_words"] == 0
        assert output["unique_words"] == 0
        assert output["top_words"] == {}

    def test_missing_file(self, tmp_path):
        missing_file = tmp_path / "missing.txt"
        result = subprocess.run(
            [sys.executable, "main.py", str(missing_file), "--json"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        assert result.stderr
        assert "Invalid/missing filepath. Try again" in result.stderr

    def test_missing_argument(self):
        result = subprocess.run(
            [sys.executable, "main.py"], capture_output=True, text=True
        )
        assert result.returncode == 2
        assert result.stderr
        assert "usage: main.py" in result.stderr
