import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


class TestCheck(unittest.TestCase):
    def check_suite(self, source):
        with tempfile.TemporaryDirectory() as tmp:
            suite = Path(tmp) / "check_suite"
            suite.mkdir()
            (suite / "__init__.py").touch()
            (suite / "example.py").write_text(textwrap.dedent(source), encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-c",
                    "import sys; from asv_runner.check import _check; "
                    "_check(sys.argv[1:])",
                    str(suite),
                ],
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.stderr, "")
        return result.returncode, result.stdout

    def test_reports_all_invalid_signatures(self):
        code, output = self.check_suite(
            """
            class Invalid:
                def setup(self, missing):
                    raise AssertionError("setup must not run")

                def time_measure(self, missing):
                    raise AssertionError("benchmark must not run")

                def teardown(self, missing):
                    raise AssertionError("teardown must not run")

            def track_other(missing):
                raise AssertionError("benchmark must not run")
            """
        )
        self.assertEqual(code, 1)
        for diagnostic in (
            "example.Invalid.time_measure: setup",
            "example.Invalid.time_measure: call",
            "example.Invalid.time_measure: teardown",
            "example.track_other: call",
        ):
            with self.subTest(diagnostic=diagnostic):
                self.assertIn(diagnostic, output)

    def test_exits_successfully_for_valid_signatures(self):
        code, output = self.check_suite(
            """
            def track_value():
                raise AssertionError("benchmark must not run")
            """
        )
        self.assertEqual(code, 0)
        self.assertEqual(output, "")
