"""
conftest.py - Shared Fixtures for Testing Exercises

This file demonstrates how to create fixtures that are automatically
available to all tests in this directory.

pytest automatically discovers conftest.py files and makes their
fixtures available to all test files in the same directory and subdirectories.
"""

import pytest


# ============================================================================
# Shared Fixtures (Available to all tests in 04_testing/)
# ============================================================================

@pytest.fixture
def sample_data():
    """
    Provide sample data for tests.

    This fixture is available to all test files in this directory
    without needing to import it.
    """
    return {
        'name': 'Test User',
        'email': 'test@example.com',
        'age': 25
    }


@pytest.fixture
def temp_list():
    """Provide a temporary list for testing."""
    return [1, 2, 3, 4, 5]


# ============================================================================
# Example: Fixture Scope
# ============================================================================

@pytest.fixture(scope="module")
def expensive_resource():
    """
    Expensive resource created once per module.

    Use scope="module" for resources that are expensive to create
    and can be safely shared across multiple tests.
    """
    print("\n[SETUP] Creating expensive resource")
    resource = {"connection": "database", "status": "connected"}

    yield resource

    print("\n[TEARDOWN] Cleaning up expensive resource")


# ============================================================================
# Example: Autouse Fixture
# ============================================================================

@pytest.fixture(autouse=True)
def reset_state():
    """
    Fixture that runs automatically for every test.

    Use autouse=True for fixtures that should run for every test
    without explicitly requesting them.
    """
    # Setup before each test
    yield
    # Teardown after each test
    # In real scenarios: reset global state, clear caches, etc.


# ============================================================================
# Pytest Configuration Hooks (Advanced)
# ============================================================================

def pytest_configure(config):
    """
    Called before test collection.

    Use this to configure pytest behavior.
    """
    config.addinivalue_line(
        "markers",
        "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )


# ============================================================================
# Usage in Tests
# ============================================================================

"""
To use fixtures from conftest.py in your tests:

def test_something(sample_data):
    # sample_data fixture is automatically available
    assert sample_data['name'] == 'Test User'

def test_another(temp_list):
    # temp_list fixture is automatically available
    assert len(temp_list) == 5

No imports needed! pytest discovers conftest.py automatically.
"""
