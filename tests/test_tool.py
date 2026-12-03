import os
import tempfile
from pathlib import Path
from dead_code_hunter.scanner import scan_codebase


def test_scan_codebase_detects_dead_code():
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir)
        
        # Create a file with used and unused functions
        code_content = (
            "def used_function():\n"
            "    return 42\n"
            "\n"
            "def unused_dead_function():\n"
            "    return 99\n"
            "\n"
            "class UnusedClass:\n"
            "    pass\n"
            "\n"
            "def main():\n"
            "    print(used_function())\n"
            "\n"
            "if __name__ == '__main__':\n"
            "    main()\n"
        )
        
        test_file = tmp_path / "sample.py"
        test_file.write_text(code_content)

        results = scan_codebase(str(tmp_path))
        
        assert str(test_file) in results
        dead_names = [item["name"] for item in results[str(test_file)]]
        
        assert "unused_dead_function" in dead_names
        assert "UnusedClass" in dead_names
        assert "used_function" not in dead_names
        assert "main" not in dead_names
