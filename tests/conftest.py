"""Test conftest to configure test environment."""

import pathlib
import sys

# Put project root on sys.path so tests can import `src` package normally.
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
