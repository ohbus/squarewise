"""Regression tests for secure secret-file generation."""

from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from tools.ops.generate_secrets import generate_secrets, main


class GenerateSecretsTest(unittest.TestCase):
    """Protect secret serialization, file permissions, and CLI redaction."""

    def test_all_formats_write_the_required_keys(self) -> None:
        """Each supported format writes every generated configuration key."""
        with tempfile.TemporaryDirectory() as directory:
            for output_format in ("env", "export", "json"):
                output_path = Path(directory) / f"secrets-{output_format}"
                result = main(["--format", output_format, "--output", str(output_path)])
                self.assertEqual(result, 0)
                contents = output_path.read_text(encoding="utf-8")
                if output_format == "json":
                    values = json.loads(contents)
                    self.assertEqual(set(values), set(generate_secrets()))
                else:
                    self.assertEqual(
                        {line.removeprefix("export ").split("=", 1)[0] for line in contents.splitlines()},
                        set(generate_secrets()),
                    )

    def test_generated_file_is_owner_only(self) -> None:
        """Secret files are restricted to owner read/write permissions."""
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "secrets.env"
            self.assertEqual(main(["--output", str(output_path)]), 0)
            self.assertEqual(os.stat(output_path).st_mode & 0o777, 0o600)

    def test_stdout_contains_only_output_path(self) -> None:
        """Generated values never appear in the CLI's standard output."""
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "secrets.env"
            stdout = io.StringIO()
            with redirect_stdout(stdout):
                self.assertEqual(main(["--output", str(output_path)]), 0)
            self.assertEqual(stdout.getvalue(), f"{output_path}\n")
            for value in output_path.read_text(encoding="utf-8").splitlines():
                self.assertNotIn(value, stdout.getvalue())

    def test_unwritable_output_path_returns_failure(self) -> None:
        """An output path whose parent is not a directory fails cleanly."""
        with tempfile.NamedTemporaryFile() as parent:
            output_path = Path(parent.name) / "secrets.env"
            stderr = io.StringIO()
            with redirect_stderr(stderr):
                result = main(["--output", str(output_path)])
            self.assertEqual(result, 1)
            self.assertIn("unable to write secret file", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
