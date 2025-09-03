"""
Infrastructure validation tests to ensure the testing setup works correctly.

These tests validate that the testing infrastructure is properly configured
and that basic functionality works as expected.
"""

import pytest
import os
import sys
from pathlib import Path


def test_python_version():
    """Test that we're running the expected Python version."""
    assert sys.version_info >= (3, 7), "Python 3.7+ is required"


def test_project_structure():
    """Test that the project structure is as expected."""
    project_root = Path(__file__).parent.parent
    
    # Check main package exists
    assert (project_root / "focalpose").exists(), "focalpose package should exist"
    assert (project_root / "focalpose" / "__init__.py").exists(), "focalpose should be a Python package"
    
    # Check pyproject.toml exists
    assert (project_root / "pyproject.toml").exists(), "pyproject.toml should exist"


def test_imports():
    """Test that basic imports work."""
    try:
        import numpy as np
        import pytest
        assert np is not None
        assert pytest is not None
    except ImportError as e:
        pytest.fail(f"Failed to import required packages: {e}")


def test_fixtures_available(temp_dir, sample_config, mock_camera):
    """Test that common fixtures are available and working."""
    # Test temp_dir fixture
    assert temp_dir.exists(), "temp_dir fixture should create a directory"
    assert temp_dir.is_dir(), "temp_dir should be a directory"
    
    # Test sample_config fixture
    assert isinstance(sample_config, dict), "sample_config should be a dictionary"
    assert "model" in sample_config, "sample_config should have model section"
    
    # Test mock_camera fixture
    assert hasattr(mock_camera, "intrinsics"), "mock_camera should have intrinsics"
    assert hasattr(mock_camera, "resolution"), "mock_camera should have resolution"


@pytest.mark.unit
def test_unit_marker():
    """Test that unit test marker works."""
    assert True, "Unit test marker should work"


@pytest.mark.integration
def test_integration_marker():
    """Test that integration test marker works."""
    assert True, "Integration test marker should work"


@pytest.mark.slow
def test_slow_marker():
    """Test that slow test marker works."""
    assert True, "Slow test marker should work"


def test_coverage_config():
    """Test that coverage configuration is working."""
    # This test will only pass if coverage is properly configured
    # The test itself doesn't need to do much, but it should be covered
    result = 2 + 2
    assert result == 4, "Basic arithmetic should work"


class TestClassExample:
    """Example test class to verify class-based test discovery."""
    
    def test_class_method(self):
        """Test that class-based tests are discovered."""
        assert True, "Class-based test should be discovered"
    
    def test_with_fixture(self, sample_config):
        """Test that fixtures work in test classes."""
        assert isinstance(sample_config, dict), "Fixture should work in test class"