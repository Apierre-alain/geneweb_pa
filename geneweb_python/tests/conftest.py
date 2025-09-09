"""Test configuration and fixtures."""

import pytest


@pytest.fixture
def sample_test_data():
    """Sample test data for TDD development."""
    return {
        "test_string": "foo bar",
        "test_numbers": [1, 10, 100, 1000],
        "test_places": ["[foo-bar] - boobar (baz)", "simple place"],
    }
