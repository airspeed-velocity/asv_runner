"""Class pretty_source replaces the method source (asv_runner#57)."""

import os
import sys
import unittest
from hashlib import sha256

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from asv_runner.benchmarks.time import TimeBenchmark  # noqa: E402


class ClassPretty:
    pretty_source = "def time_run():\n    return 'displayed'\n"

    def setup(self):
        self.ready = "setup_marker"

    def time_run(self):
        return "raw_method_body"


class CallableWins:
    pretty_source = "class_level_text"

    def time_run(self):
        return "raw_method_body"

    time_run.pretty_source = "callable_level_text"


class Unset:
    def time_run(self):
        return "raw_method_body"


class NonStrPretty:
    pretty_source = 123

    def time_run(self):
        return "nonstr_body"


class TestPrettySource(unittest.TestCase):
    def test_class_pretty_source_overrides_method_source(self):
        inst = ClassPretty()
        func = inst.time_run
        bench = TimeBenchmark("mod.ClassPretty.time_run", func, [func, inst])
        code = bench.code
        self.assertIn("displayed", code)
        self.assertNotIn("raw_method_body", code)
        self.assertIn("class ClassPretty:", code)
        self.assertLess(code.index("displayed"), code.index("setup_marker"))
        self.assertEqual(bench.version, sha256(code.encode("utf-8")).hexdigest())

        winner = CallableWins()
        wfunc = winner.time_run
        wbench = TimeBenchmark("mod.CallableWins.time_run", wfunc, [wfunc, winner])
        self.assertIn("callable_level_text", wbench.code)
        self.assertNotIn("class_level_text", wbench.code)
        self.assertIn("class CallableWins:", wbench.code)

        plain = Unset()
        pfunc = plain.time_run
        pbench = TimeBenchmark("mod.Unset.time_run", pfunc, [pfunc, plain])
        self.assertIn("raw_method_body", pbench.code)
        self.assertNotEqual(pbench.version, bench.version)

        bad = NonStrPretty()
        bfunc = bad.time_run
        built = TimeBenchmark("mod.NonStrPretty.time_run", bfunc, [bfunc, bad])
        inspected = TimeBenchmark("mod.NonStrPretty.time_run", bfunc, [bfunc])
        self.assertEqual(built.code, inspected.code)


if __name__ == "__main__":
    unittest.main()
