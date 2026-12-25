"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import logsifter


def test_version_is_set() -> None:
    assert logsifter.__version__
