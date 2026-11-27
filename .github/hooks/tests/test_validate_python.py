import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "validate-python.py"


class ValidatePythonHookTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)

    def run_hook(self, arguments):
        event = {"cwd": str(self.root), "toolName": "edit", "toolArgs": arguments}
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=json.dumps(event),
            text=True,
            capture_output=True,
            check=True,
        )
        return json.loads(result.stdout)

    def test_valid_python_and_non_python_edits(self):
        (self.root / "valid.py").write_text("value = 1\n", encoding="utf-8")
        self.assertEqual(self.run_hook({"path": "valid.py"}), {})
        self.assertEqual(self.run_hook({"path": "notes.md"}), {})
        self.assertFalse((self.root / "__pycache__").exists())

    def test_invalid_python_reports_line(self):
        (self.root / "invalid.py").write_text("def broken(:\n", encoding="utf-8")
        result = self.run_hook(json.dumps({"file_path": "invalid.py"}))
        self.assertIn("invalid.py: error de sintaxis en línea 1", result["additionalContext"])

    def test_patch_checks_multiple_files_and_move_destination(self):
        (self.root / "good.py").write_text("value = 1\n", encoding="utf-8")
        (self.root / "moved.py").write_text("invalid =\n", encoding="utf-8")
        patch = (
            "*** Begin Patch\n"
            "*** Add File: good.py\n"
            "*** Update File: old.py\n"
            "*** Move to: moved.py\n"
            "*** Delete File: removed.py\n"
            "*** End Patch\n"
        )
        result = self.run_hook({"input": patch})
        self.assertIn("moved.py: error de sintaxis", result["additionalContext"])
        self.assertNotIn("old.py", result["additionalContext"])
        self.assertNotIn("removed.py", result["additionalContext"])
        self.assertIn("moved.py", self.run_hook(json.dumps(patch))["additionalContext"])

    def test_missing_file_and_unrecognized_arguments_are_visible(self):
        self.assertIn("no se pudo leer", self.run_hook({"path": "missing.py"})["additionalContext"])
        self.assertIn("No se pudo validar", self.run_hook({"unexpected": "value"})["additionalContext"])


if __name__ == "__main__":
    unittest.main()
