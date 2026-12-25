"""Smoke tests for the package entry point."""

import subprocess
import sys
import unittest


class EntryPointTests(unittest.TestCase):
    """Verify that the package can be started as a module."""

    def test_module_runs(self) -> None:
        """Run the package without connecting to Discord."""
        result = subprocess.run(
            [sys.executable, "-m", "orbitron"],
            capture_output=True,
            check=True,
            text=True,
        )
        self.assertEqual(result.stdout.strip(), "Hello from orbitron!")


if __name__ == "__main__":
    unittest.main()
