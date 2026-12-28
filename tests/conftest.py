import pytest

def pytest_configure(config):
    config.addinivalue_line("markers", "legacy: mark test as legacy from original test file")
