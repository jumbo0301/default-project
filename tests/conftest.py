"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from default_project.config import Settings


@pytest.fixture
def settings() -> Settings:
    return Settings.from_env()
