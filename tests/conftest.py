"""
Shared pytest fixtures for the focalpose project.

This module contains common fixtures that can be used across all test files.
"""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import numpy as np


@pytest.fixture
def temp_dir():
    """Create a temporary directory that is cleaned up after the test."""
    temp_dir = tempfile.mkdtemp()
    yield Path(temp_dir)
    shutil.rmtree(temp_dir)


@pytest.fixture
def sample_config():
    """Provide a sample configuration dictionary for testing."""
    return {
        "model": {
            "name": "test_model",
            "parameters": {
                "learning_rate": 0.001,
                "batch_size": 32
            }
        },
        "data": {
            "dataset_path": "/path/to/dataset",
            "image_size": (224, 224)
        }
    }


@pytest.fixture
def mock_camera():
    """Create a mock camera object for testing."""
    camera = Mock()
    camera.intrinsics = np.eye(3)
    camera.resolution = (640, 480)
    camera.project = MagicMock(return_value=np.array([[320, 240]]))
    return camera


@pytest.fixture
def sample_image_array():
    """Provide a sample image array for testing."""
    return np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)


@pytest.fixture
def mock_dataset():
    """Create a mock dataset object for testing."""
    dataset = Mock()
    dataset.__len__ = Mock(return_value=100)
    dataset.__getitem__ = Mock(return_value={
        'image': np.random.rand(3, 224, 224),
        'label': 0
    })
    return dataset


@pytest.fixture
def sample_pose_data():
    """Provide sample pose data for testing."""
    return {
        'rotation': np.eye(3),
        'translation': np.array([0, 0, 1]),
        'quaternion': np.array([0, 0, 0, 1])
    }


@pytest.fixture(autouse=True)
def reset_random_seeds():
    """Reset random seeds before each test for reproducibility."""
    np.random.seed(42)
    # Add other random seed resets as needed for torch, etc.


@pytest.fixture
def mock_logger():
    """Create a mock logger for testing."""
    logger = Mock()
    logger.info = Mock()
    logger.warning = Mock()
    logger.error = Mock()
    logger.debug = Mock()
    return logger


@pytest.fixture
def cleanup_files():
    """Fixture to clean up files created during tests."""
    files_to_cleanup = []
    
    def add_file(filepath):
        files_to_cleanup.append(Path(filepath))
    
    yield add_file
    
    # Cleanup
    for filepath in files_to_cleanup:
        if filepath.exists():
            if filepath.is_file():
                filepath.unlink()
            elif filepath.is_dir():
                shutil.rmtree(filepath)